
# MediHub frontend

React + Vite frontend for the MediHub medical information assistant.

## Run locally

```bash
npm install
cp .env.example .env
npm run dev
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Default local configuration:

- API: http://localhost:8000
- WebSocket: ws://localhost:8000/ws/chat

## WebSocket message contract

The chat page sends:

```json
{
  "question": "What are common migraine symptoms?"
}
```

It expects JSON messages such as:

```json
{"type":"token","token":"A migraine"}
{"type":"sources","sources":[{"title":"Medical reference","page":12}]}
{"type":"done"}
```

It also understands `chunk`, `final`, `response`, and `error` event types.

## Image-analysis integration

The image page sends multipart/form-data to
`VITE_IMAGE_ENDPOINT` (default `/api/analyze-image`).

Fields:

- `file`: image file
- `question`: user's prompt

Expected JSON response:

```json
{
  "answer": "Image analysis result",
  "sources": []
}
```

The FastAPI backend must implement this route and connect it to the
existing vision graph.

## Voice

Voice input uses the browser Web Speech API
(`SpeechRecognition` / `webkitSpeechRecognition`) to transcribe
speech into the chat text box.

Browser support varies. Chrome and Edge are recommended.

Audio is not uploaded to the server by this implementation.

## Build

```bash
npm run build
```
