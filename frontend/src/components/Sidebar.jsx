
import {
  Activity,
  MessageCircle,
  Image,
  BookOpen,
  Clock3,
  Plus,
  X
} from "lucide-react";

export default function Sidebar({
  active,
  setActive,
  open,
  onClose,
  onNewChat
}) {
  const items = [
    { id: "chat", label: "AI Medical Chat", icon: MessageCircle },
    { id: "image", label: "Image analysis", icon: Image },
    { id: "knowledge", label: "Knowledge base", icon: BookOpen }
  ];

  return (
    <>
      {open && (
        <button
          className="sidebar-scrim"
          onClick={onClose}
          aria-label="Close navigation"
        />
      )}

      <aside className={`sidebar ${open ? "sidebar-open" : ""}`}>
        <div className="side-brand">
          <span className="brand-mark">
            <Activity size={21} />
          </span>

          <div>
            <b>MediHub</b>
            <small>YOUR HEALTH KNOWLEDGE SPACE</small>
          </div>

          <button className="mobile-close" onClick={onClose}>
            <X size={18} />
          </button>
        </div>

        <button className="new-chat" onClick={onNewChat}>
          <Plus size={17} />
          Start new conversation
        </button>

        <p className="nav-label">WORKSPACE</p>

        <nav>
          {items.map(({ id, label, icon: Icon }) => (
            <button
              key={id}
              className={`nav-item ${active === id ? "active" : ""}`}
              onClick={() => {
                setActive(id);
                onClose();
              }}
            >
              <Icon size={18} />
              {label}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="history-title">
            <Clock3 size={15} />
            RECENT SESSION
          </div>

          <p>Your current conversation</p>

          <div className="safety-card">
            <Activity size={18} />
            <div>
              <b>Medical safety</b>
              <small>
                Information is educational and does not replace professional
                medical advice.
              </small>
            </div>
          </div>

          <small className="side-version">MEDIHUB · AI ASSISTANT</small>
        </div>
      </aside>
    </>
  );
}
