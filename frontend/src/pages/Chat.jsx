
import { useEffect, useRef, useState } from "react";
import { Sparkles, RotateCcw, AlertCircle } from "lucide-react";

import MessageBubble from "../components/MessageBubble.jsx";
import ChatInput from "../components/ChatInput.jsx";
import SuggestedQuestions from "../components/SuggestedQuestions.jsx";

import { WS_URL, analyzeImage } from "../services/api.js";

const stamp = () =>
  new Date().toLocaleTimeString([], {
    hour: "2-digit",
    minute: "2-digit"
  });

export default function Chat({ resetSignal }) {
  const [messages, setMessages] = useState([]);
  const [busy, setBusy] = useState(false);
  const [connection, setConnection] = useState("connecting");
  const [notice, setNotice] = useState("");

  const wsRef = useRef(null);
  const messagesEnd = useRef(null);
  const activeAssistantId = useRef(null);

  useEffect(() => {
    messagesEnd.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  useEffect(() => {
    let socket;
    let retry;
    let disposed = false;

    const connect = () => {
      if (disposed) return;

      socket = new WebSocket(WS_URL);
      wsRef.current = socket;

      socket.onopen = () => setConnection("online");

      socket.onclose = () => {
        setConnection("offline");

        if (!disposed) {
          retry = setTimeout(connect, 3000);
        }
      };

      socket.onerror = () => setConnection("offline");

      socket.onmessage = event => {
        let data;

        try {
          data = JSON.parse(event.data);
        } catch {
          return;
        }

        const id = activeAssistantId.current;

        if (data.type === "token" || data.type === "chunk") {
          setMessages(prev =>
            prev.map(m =>
              m.id === id
                ? {
                    ...m,
                    content: m.content + (data.token ?? data.content ?? "")
                  }
                : m
            )
          );
        } else if (data.type === "sources") {
          const sources = data.sources || data.documents || [];

          setMessages(prev =>
            prev.map(m => (m.id === id ? { ...m, sources } : m))
          );
        }else if (data.type === "done" || data.type === "complete") {
  if (data.sources) {
    setMessages(prev =>
      prev.map(m =>
        m.id === id ? { ...m, sources: data.sources } : m
      )
    );
  }

        setBusy(false);
        activeAssistantId.current = null;
        } else if (data.type === "error") {
          setMessages(prev =>
            prev.map(m =>
              m.id === id
                ? {
                    ...m,
                    error: data.message || data.error || "The request failed."
                  }
                : m
            )
          );

          setBusy(false);
          activeAssistantId.current = null;
        } else if (data.type === "start") {
          // Assistant placeholder is already displayed.
        } else if (data.type === "final" || data.type === "response") {
          const answer =
            data.answer || data.response || data.content || "";

          setMessages(prev =>
            prev.map(m =>
              m.id === id
                ? {
                    ...m,
                    content: answer,
                    sources: data.sources || m.sources
                  }
                : m
            )
          );

          setBusy(false);
          activeAssistantId.current = null;
        }
      };
    };

    connect();

    return () => {
      disposed = true;
      clearTimeout(retry);
      socket?.close();
    };
  }, []);

  useEffect(() => {
    if (resetSignal) {
      setMessages([]);
      setNotice("");
    }
  }, [resetSignal]);

  function sendQuestion(question) {
    if (!question.trim() || busy) return;

    const socket = wsRef.current;

    if (!socket || socket.readyState !== WebSocket.OPEN) {
      setNotice(
        "The backend is not connected. Start the FastAPI and Redis services, then try again."
      );
      return;
    }

    setNotice("");

    const userId = crypto.randomUUID();
    const assistantId = crypto.randomUUID();

    activeAssistantId.current = assistantId;

    setMessages(prev => [
      ...prev,
      {
        id: userId,
        role: "user",
        content: question,
        time: stamp()
      },
      {
        id: assistantId,
        role: "assistant",
        content: "",
        time: stamp()
      }
    ]);

    setBusy(true);
    socket.send(JSON.stringify({ query: question }));
  }

  async function sendImage(file, question) {
    const preview = URL.createObjectURL(file);

    setMessages(prev => [
      ...prev,
      {
        id: crypto.randomUUID(),
        role: "user",
        content: question || "Please analyze this medical image.",
        image: preview,
        time: stamp()
      }
    ]);

    setBusy(true);
    setNotice("");

    try {
      const result = await analyzeImage(file, question);

      const answer =
        result.answer ||
        result.response ||
        result.final_answer ||
        "Image analysis completed, but the backend returned no answer text.";

      setMessages(prev => [
        ...prev,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: answer,
          sources: result.sources || result.retrieved_documents || [],
          time: stamp()
        }
      ]);
    } catch (err) {
      setNotice(
        `Image analysis endpoint is not connected: ${err.message}. Your backend needs to expose the configured image endpoint.`
      );
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="chat-page">
      <div className="chat-heading">
        <div>
          <div className="eyebrow">
            <Sparkles size={14} />
            YOUR MEDICAL KNOWLEDGE ASSISTANT
          </div>

          <h1>Ask with confidence.</h1>

          <p>
            Explore health topics with AI responses grounded in your medical
            knowledge base.
          </p>
        </div>

        <button
          className="reset-inline"
          onClick={() => setMessages([])}
        >
          <RotateCcw size={15} />
          Clear chat
        </button>
      </div>

      <div className="connection-line">
        <span className={`status-dot ${connection}`} />

        {connection === "online"
          ? "AI service connected"
          : connection === "connecting"
          ? "Connecting to AI service…"
          : "Backend disconnected"}

        <span className="connection-note">
          Your conversation is handled by your configured backend.
        </span>
      </div>

      <div className="conversation">
        {messages.length === 0 ? (
          <SuggestedQuestions onSelect={sendQuestion} />
        ) : (
          <div className="message-list">
            {messages.map(m => (
              <MessageBubble key={m.id} message={m} />
            ))}

            {busy && (
              <div className="thinking-label">
                <span className="pulse-dot" />
                MediHub is working on your response…
              </div>
            )}

            <div ref={messagesEnd} />
          </div>
        )}
      </div>

      {notice && (
        <div className="notice">
          <AlertCircle size={16} />
          {notice}
        </div>
      )}

      <ChatInput
        onSend={sendQuestion}
        onImage={sendImage}
        disabled={busy}
        onVoiceText={(v, e) => e && setNotice(e)}
      />

      <p className="disclaimer">
        MediHub is for educational purposes only. It does not provide a
        diagnosis or replace a qualified healthcare professional. If you think
        you may have an emergency, seek urgent medical care.
      </p>
    </div>
  );
}
