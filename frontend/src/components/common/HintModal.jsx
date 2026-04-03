export default function HintModal({ isOpen, onClose, title, content }) {
  if (!isOpen) {
    return null;
  }

  return (
    <div className="hint-modal-overlay">
      <div className="hint-modal-card">
        <div className="hint-modal-header">
          <h3>{title}</h3>
          <button className="hint-close-btn" onClick={onClose}>
            ×
          </button>
        </div>

        <div className="hint-modal-body">
          <p>{content}</p>
        </div>
      </div>
    </div>
  );
}