
import { Activity, ShieldCheck, RotateCcw, Menu } from "lucide-react";

export default function Header({ onReset, onMenu }) {
  return (
    <header className="topbar">
      <button className="brand" onClick={onMenu} aria-label="Toggle navigation">
        <span className="brand-mark">
          <Activity size={23} />
        </span>
        <span>
          <strong>MediHub</strong>
          <small>Multimodal medical assistant</small>
        </span>
      </button>

      <div className="header-right">
        <span className="privacy-pill">
          <ShieldCheck size={15} />
          Educational use only
        </span>

        <button className="icon-button" onClick={onReset} title="Reset conversation">
          <RotateCcw size={17} />
          <span>New chat</span>
        </button>

        <button className="mobile-menu icon-button" onClick={onMenu} aria-label="Open menu">
          <Menu />
        </button>
      </div>
    </header>
  );
}
