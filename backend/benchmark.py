
import asyncio
import json
import time
import statistics
import websockets


URL = "ws://localhost:8000/ws/chat"
QUERIES = [
    "What is a common cause of headaches?",
    "What are common symptoms of dehydration?",
    "Explain the importance of sleep.",
    "What is blood pressure?",
    "What causes a sore throat?",
    "What is a balanced diet?",
    "Why is hydration important?",
    "What are common cold symptoms?",
    "What is the role of the heart?",
    "How does the immune system work?"
]


async def measure(query):
    async with websockets.connect(URL) as ws:
        start = time.perf_counter()

        await ws.send(json.dumps({"query": query}))

        while True:
            msg = json.loads(await ws.recv())

            if msg["type"] == "chunk":
                return (time.perf_counter() - start) * 1000

            if msg["type"] == "error":
                raise RuntimeError(msg["message"])


async def main():
    results = []

    for query in QUERIES:
        try:
            value = await measure(query)
            results.append(value)
            print(f"{value:.2f} ms")
        except Exception as e:
            print(f"Failed: {e}")

    if not results:
        print("No successful benchmark requests.")
        return

    results.sort()

    p95_index = max(0, int(0.95 * len(results) + 0.999999) - 1)

    print("\nBenchmark results")
    print(f"Successful requests: {len(results)}")
    print(f"Median first chunk: {statistics.median(results):.2f} ms")
    print(f"P95 first chunk: {results[p95_index]:.2f} ms")


if __name__ == "__main__":
    asyncio.run(main())
