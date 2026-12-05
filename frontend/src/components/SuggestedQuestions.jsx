
import {
  BookOpen,
  HeartPulse,
  Brain,
  ShieldCheck
} from "lucide-react";

const suggestions = [
  {
    icon: HeartPulse,
    title: "Understand a health condition",
    description: "Learn about symptoms, causes and treatments.",
    question: "Explain diabetes, its symptoms, causes and treatment options."
  },
  {
    icon: Brain,
    title: "Explore medical science",
    description: "Understand medical concepts in simple language.",
    question: "Explain how the human immune system works."
  },
  {
    icon: BookOpen,
    title: "Ask about medications",
    description: "Explore medicine information and precautions.",
    question: "What information should I know before taking a prescribed medication?"
  },
  {
    icon: ShieldCheck,
    title: "Preventive healthcare",
    description: "Learn about prevention and healthy habits.",
    question: "What are some important preventive healthcare practices?"
  }
];

export default function SuggestedQuestions({ onSelect }) {
  return (
    <div className="suggestions">
      <div className="suggestions-intro">
        <div className="suggestion-symbol">
          <HeartPulse size={25} />
        </div>

        <h2>How can I help you today?</h2>

        <p>
          Ask a medical question or choose a topic to get started.
        </p>
      </div>

      <div className="suggestion-grid">
        {suggestions.map((item, index) => {
          const Icon = item.icon;

          return (
            <button
              className="suggestion-card"
              key={index}
              onClick={() => onSelect(item.question)}
            >
              <span className="suggestion-icon">
                <Icon size={19} />
              </span>

              <span className="suggestion-content">
                <strong>{item.title}</strong>
                <small>{item.description}</small>
              </span>
            </button>
          );
        })}
      </div>
    </div>
  );
}
