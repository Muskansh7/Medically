
import {
  BookOpen,
  Database,
  ShieldCheck
} from "lucide-react";

export default function Knowledge() {
  return (
    <div className="utility-page">
      <div className="page-intro">
        <div className="eyebrow">
          <BookOpen size={15} />
          KNOWLEDGE BASE
        </div>

        <h1>Grounded medical knowledge</h1>

        <p>
          MediHub can display source references returned by your
          retrieval pipeline alongside each answer.
        </p>
      </div>

      <div className="knowledge-card">
        <Database size={28} />

        <h2>Connected to your RAG workflow</h2>

        <p>
          When the backend sends a <code>sources</code> event,
          the references appear below the relevant assistant
          response in AI Medical Chat.
        </p>

        <div className="knowledge-note">
          <ShieldCheck size={17} />
          Prefer answers supported by retrieved medical sources.
          Always verify important health information with a
          qualified clinician.
        </div>
      </div>
    </div>
  );
}
