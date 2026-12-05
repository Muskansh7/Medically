
import { useState } from "react";
import {
  Bot,
  User,
  FileText,
  AlertCircle,
  Copy,
  Check
} from "lucide-react";

export default function MessageBubble({ message }) {
  const [copied, setCopied] = useState(false);
  const isUser = message.role === "user";

  async function copy() {
    await navigator.clipboard.writeText(message.content || "");
    setCopied(true);
    setTimeout(() => setCopied(false), 1200);
  }

  return (
    <div className={`message-row ${isUser ? "user-row" : "assistant-row"}`}>
      <div className={`avatar ${isUser ? "user-avatar" : "bot-avatar"}`}>
        {isUser ? <User size={17} /> : <Bot size={18} />}
      </div>

      <div className="message-content">
        <div className="message-meta">
          <b>{isUser ? "You" : "MediHub AI"}</b>
          <span>{message.time || "Just now"}</span>
        </div>

        {message.image && (
          <img
            className="message-image"
            src={message.image}
            alt="Uploaded medical image"
          />
        )}

        <div className={`bubble ${isUser ? "user-bubble" : "assistant-bubble"}`}>
          {message.content ? (
            <p>{message.content}</p>
          ) : (
            <span className="typing">
              <i />
              <i />
              <i />
            </span>
          )}

          {!isUser && message.content && (
            <button
              className="copy-button"
              onClick={copy}
              title="Copy answer"
            >
              {copied ? <Check size={14} /> : <Copy size={14} />}
            </button>
          )}
        </div>

        {!!message.sources?.length && (
          <div className="sources">
            <div className="sources-heading">
              <FileText size={14} />
              Knowledge-base references
            </div>

            {message.sources.map((s, i) => (
              <div className="source-item" key={i}>
                <span>{i + 1}</span>
                <div>
                  <b>{s.title || s.source || s.name || `Reference ${i + 1}`}</b>
                  {s.page && <small>Page {s.page}</small>}
                </div>
              </div>
            ))}
          </div>
        )}

        {message.error && (
          <div className="inline-error">
            <AlertCircle size={14} />
            {message.error}
          </div>
        )}
      </div>
    </div>
  );
}
