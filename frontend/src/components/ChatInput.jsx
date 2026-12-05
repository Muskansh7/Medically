
import { useRef, useState } from "react";
import {
  ArrowUp,
  Paperclip,
  Mic,
  Square,
  X,
  Image as ImageIcon
} from "lucide-react";

export default function ChatInput({
  onSend,
  onImage,
  disabled,
  onVoiceText
}) {
  const [text, setText] = useState("");
  const [file, setFile] = useState(null);
  const [recording, setRecording] = useState(false);

  const fileRef = useRef(null);
  const recognitionRef = useRef(null);

  function startVoice() {
    const SpeechRecognition =
      window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
      onVoiceText?.(
        null,
        "Voice input is not supported in this browser. Try Chrome or Edge."
      );
      return;
    }

    const recognition = new SpeechRecognition();

    recognition.lang = "en-IN";
    recognition.interimResults = false;
    recognition.continuous = false;

    recognition.onresult = e => {
      const spoken = e.results[0][0].transcript;
      setText(v => (v ? `${v} ${spoken}` : spoken));
    };

    recognition.onerror = () => {
      onVoiceText?.(null, "Could not capture speech. Please try again.");
    };

    recognition.onend = () => setRecording(false);

    recognitionRef.current = recognition;
    setRecording(true);
    recognition.start();
  }

  function stopVoice() {
    recognitionRef.current?.stop();
    setRecording(false);
  }

  function submit(e) {
    e.preventDefault();

    if (file) {
      onImage(file, text.trim());
      setFile(null);
      setText("");
      return;
    }

    if (text.trim()) {
      onSend(text.trim());
      setText("");
    }
  }

  return (
    <form className="composer" onSubmit={submit}>
      {file && (
        <div className="attachment-chip">
          <ImageIcon size={15} />
          <span>{file.name}</span>
          <button type="button" onClick={() => setFile(null)}>
            <X size={14} />
          </button>
        </div>
      )}

      <div className="composer-main">
        <textarea
          value={text}
          onChange={e => setText(e.target.value)}
          onKeyDown={e => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              submit(e);
            }
          }}
          placeholder="Describe symptoms or ask a medical question..."
          rows={1}
          disabled={disabled}
        />

        <button
          type="submit"
          className="send-button"
          disabled={disabled || (!text.trim() && !file)}
          aria-label="Send message"
        >
          <ArrowUp size={20} />
        </button>
      </div>

      <div className="composer-tools">
        <div className="tool-group">
          <button
            type="button"
            className="tool-button"
            onClick={() => fileRef.current?.click()}
          >
            <Paperclip size={15} />
            Attach image
          </button>

          <input
            ref={fileRef}
            hidden
            type="file"
            accept="image/*"
            onChange={e => setFile(e.target.files?.[0] || null)}
          />

          <button
            type="button"
            className={`tool-button ${recording ? "recording" : ""}`}
            onClick={recording ? stopVoice : startVoice}
          >
            {recording ? <Square size={14} /> : <Mic size={15} />}
            {recording ? "Stop recording" : "Voice input"}
          </button>
        </div>

        <span className="composer-hint">
          Enter to send · Shift + Enter for a new line
        </span>
      </div>
    </form>
  );
}
