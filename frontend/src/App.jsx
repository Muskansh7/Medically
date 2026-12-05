
import { useState } from "react";
import {
  Activity,
  Menu,
  MessageCircle,
  Image,
  BookOpen,
  Plus,
  ShieldCheck,
  RotateCcw
} from "lucide-react";

import Chat from "./pages/Chat.jsx";
import ImageAnalysis from "./pages/ImageAnalysis.jsx";
import Knowledge from "./pages/Knowledge.jsx";

export default function App() {
  const [active, setActive] = useState("chat");
  const [menuOpen, setMenuOpen] = useState(false);
  const [resetSignal, setResetSignal] = useState(0);

  const items = [
    { id: "chat", label: "AI Medical Chat", icon: MessageCircle },
    { id: "image", label: "Image analysis", icon: Image },
    { id: "knowledge", label: "Knowledge base", icon: BookOpen }
  ];

  function newChat() {
    setActive("chat");
    setResetSignal(v => v + 1);
    setMenuOpen(false);
  }

  return (
    <div className="app-shell">
      {menuOpen && (
        <button
          className="mobile-scrim"
          onClick={() => setMenuOpen(false)}
          aria-label="Close menu"
        />
      )}

      <aside className={`sidebar ${menuOpen ? "sidebar-visible" : ""}`}>
        <div className="side-brand">
          <span className="brand-mark">
            <Activity size={21} />
          </span>
          <div>
            <b>MediHub</b>
            <small>MEDICAL AI ASSISTANT</small>
          </div>
        </div>

        <button className="new-chat" onClick={newChat}>
          <Plus size={17} />
          New conversation
        </button>

        <div className="side-label">WORKSPACE</div>

        <nav>
          {items.map(({ id, label, icon: Icon }) => (
            <button
              key={id}
              onClick={() => {
                setActive(id);
                setMenuOpen(false);
              }}
              className={`nav-item ${active === id ? "active" : ""}`}
            >
              <Icon size={18} />
              {label}
            </button>
          ))}
        </nav>

        <div className="sidebar-spacer" />

        <div className="safety-card">
          <ShieldCheck size={19} />
          <div>
            <b>Health information</b>
            <small>
              Educational support, not a substitute for professional care.
            </small>
          </div>
        </div>

        <div className="side-footer">MEDIHUB · VERSION 1.0</div>
      </aside>

      <main className="main-area">
        <header className="topbar">
          <button
            className="mobile-menu"
            onClick={() => setMenuOpen(true)}
          >
            <Menu />
          </button>

          <div className="top-brand">
            <span className="brand-mark">
              <Activity size={19} />
            </span>
            <b>MediHub</b>
          </div>

          <div className="top-actions">
            <span className="top-disclaimer">
              <ShieldCheck size={14} />
              Educational use only
            </span>

            <button className="top-new" onClick={newChat}>
              <RotateCcw size={15} />
              New chat
            </button>
          </div>
        </header>

        {active === "chat" ? (
          <Chat resetSignal={resetSignal} />
        ) : active === "image" ? (
          <ImageAnalysis />
        ) : (
          <Knowledge />
        )}

        <footer className="app-footer">
          <span>© {new Date().getFullYear()} MediHub</span>
          <span>
            Designed for responsible medical information access
          </span>
        </footer>
      </main>
    </div>
  );
}
