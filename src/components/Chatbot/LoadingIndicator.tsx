import React from 'react';
import './LoadingIndicator.module.css';

interface LoadingIndicatorProps {
  message?: string;
}

const LoadingIndicator: React.FC<LoadingIndicatorProps> = ({ message = "Thinking..." }) => {
  return (
    <div className="loading-container">
      <div className="loading-spinner" aria-label="Loading">
        <div className="spinner-dot"></div>
        <div className="spinner-dot"></div>
        <div className="spinner-dot"></div>
      </div>
      <div className="loading-text">{message}</div>
    </div>
  );
};

export default LoadingIndicator;