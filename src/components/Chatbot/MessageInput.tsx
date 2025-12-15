import React, { useState } from 'react';
import './MessageInput.module.css';

interface MessageInputProps {
  onSendMessage: (message: string) => void;
  disabled?: boolean;
}

const MessageInput: React.FC<MessageInputProps> = ({ onSendMessage, disabled = false }) => {
  const [inputValue, setInputValue] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (inputValue.trim() && !disabled) {
      onSendMessage(inputValue.trim());
      setInputValue('');
    }
  };

  return (
    <form className="message-input-form" onSubmit={handleSubmit}>
      <input
        type="text"
        value={inputValue}
        onChange={(e) => setInputValue(e.target.value)}
        placeholder="Type your message here..."
        disabled={disabled}
        className="message-input"
        aria-label="Type your message"
      />
      <button
        type="submit"
        disabled={disabled || !inputValue.trim()}
        className="send-button"
        aria-label="Send message"
      >
        Send
      </button>
    </form>
  );
};

export default MessageInput;