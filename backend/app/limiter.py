
import time
import uuid
import redis.asyncio as redis

from backend.app.config import settings

r = redis.from_url(
    settings.REDIS_URL,
    decode_responses=True
)

SCRIPT = """
local key = KEYS[1]
local now = tonumber(ARGV[1])
local window = tonumber(ARGV[2])
local limit = tonumber(ARGV[3])

redis.call('ZREMRANGEBYSCORE', key, 0, now - window)

local count = redis.call('ZCARD', key)

if count >= limit then
    return 0
end

redis.call('ZADD', key, now, ARGV[4])
redis.call('EXPIRE', key, window)

return 1
"""

async def check_rate_limit(identity: str) -> bool:
    now = time.time()

    result = await r.eval(
        SCRIPT,
        1,
        f"rate:{identity}",
        now,
        settings.RATE_WINDOW,
        settings.RATE_LIMIT,
        str(uuid.uuid4())
    )

    return bool(result)


async def redis_health():
    return await r.ping()


async def close_redis():
    await r.aclose()
