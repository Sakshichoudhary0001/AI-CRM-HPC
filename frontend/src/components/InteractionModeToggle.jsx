import React from 'react';
import './InteractionModeToggle.css';

const InteractionModeToggle = ({ mode, onModeChange }) => {
  return (
    <div className="mode-toggle">
      <button
        className={`toggle-btn ${mode === 'structured' ? 'active' : ''}`}
        onClick={() => onModeChange('structured')}
      >
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <rect x="3" y="3" width="7" height="7" /><rect x="14" y="3" width="7" height="7" />
          <rect x="3" y="14" width="7" height="7" /><rect x="14" y="14" width="7" height="7" />
        </svg>
        Structured Form
      </button>
      <button
        className={`toggle-btn ${mode === 'chat' ? 'active' : ''}`}
        onClick={() => onModeChange('chat')}
      >
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
        </svg>
        AI Chat
      </button>
    </div>
  );
};

export default InteractionModeToggle;
