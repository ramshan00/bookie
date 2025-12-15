// import React, { useState, useRef, useEffect } from 'react';
// import MessageBubble from './MessageBubble';
// import MessageInput from './MessageInput';
// import LoadingIndicator from './LoadingIndicator';
// import TextSelectionHandler from './TextSelectionHandler';
// import styles from './Chatbot.module.css';

// interface Message {
//   id: string;
//   role: 'user' | 'assistant';
//   content: string;
//   timestamp: Date;
// }

// const Chatbot: React.FC = () => {
//   const [messages, setMessages] = useState<Message[]>([]);
//   const [isLoading, setIsLoading] = useState(false);
//   const [sessionId, setSessionId] = useState<string | null>(null);
//   const [selectedText, setSelectedText] = useState<string | null>(null);
//   const [isOpen, setIsOpen] = useState(false);
//   const messagesEndRef = useRef<HTMLDivElement>(null);

//   useEffect(() => {
//     if (isOpen) scrollToBottom();
//   }, [messages, isOpen]);

//   const scrollToBottom = () => {
//     messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
//   };

//   const toggleChat = () => setIsOpen(!isOpen);

//   const handleSendMessage = async (content: string) => {
//     const userMessage: Message = {
//       id: Date.now().toString(),
//       role: 'user',
//       content,
//       timestamp: new Date(),
//     };
//     setMessages(prev => [...prev, userMessage]);
//     setIsLoading(true);

//     try {
//       const requestBody: { question: string; selected_text?: string; session_id?: string } = { question: content };
//       if (selectedText) {
//         requestBody.selected_text = selectedText;
//         setSelectedText(null);
//       }
//       if (sessionId) requestBody.session_id = sessionId;

//       const { apiService } = await import('../../services/apiService');
//       const data = await apiService.query(requestBody);

//       if (data.session_id && data.session_id !== sessionId) setSessionId(data.session_id);

//       const assistantMessage: Message = {
//         id: Date.now().toString(),
//         role: 'assistant',
//         content: data.answer,
//         timestamp: new Date(),
//       };
//       setMessages(prev => [...prev, assistantMessage]);
//     } catch (error) {
//       console.error('Error sending message:', error);
//       const errorMessage: Message = {
//         id: Date.now().toString(),
//         role: 'assistant',
//         content: 'Sorry, I encountered an error. Please try again.',
//         timestamp: new Date(),
//       };
//       setMessages(prev => [...prev, errorMessage]);
//     } finally {
//       setIsLoading(false);
//     }
//   };

//   const handleTextSelection = (text: string) => setSelectedText(text);

//   return (
//     <>
//       {/* Floating chat button */}
//       <button
//         className={`${styles.chatbotToggleButton} ${isOpen ? styles.open : ''}`}
//         onClick={toggleChat}
//         aria-label={isOpen ? 'Close chat' : 'Open chat'}
//       >
//         {isOpen ? '✕' : '💬'}
//       </button>

//       {/* Chat window */}
//       {isOpen && (
//         <div className={styles.chatbotContainer}>
//           <div className={styles.chatbotHeader}>
//             <h3>RAG Chatbot</h3>
//             <button className={styles.closeButton} onClick={toggleChat} aria-label="Close chat">
//               ✕
//             </button>
//           </div>

//           <div className={styles.chatbotMessages}>
//             {messages.length === 0 ? (
//               <div className={styles.welcomeMessage}>
//                 <p>Hello! I'm your RAG Chatbot. Ask me anything about this book.</p>
//                 <p>Select text on the page to ask questions about it specifically.</p>
//               </div>
//             ) : (
//               messages.map(msg => (
//                 <MessageBubble key={msg.id} role={msg.role} content={msg.content} timestamp={msg.timestamp} />
//               ))
//             )}
//             {isLoading && <LoadingIndicator />}
//             <div ref={messagesEndRef} />
//           </div>

//           <TextSelectionHandler onTextSelected={handleTextSelection} />

//           <div className={styles.chatbotInput}>
//             <MessageInput onSendMessage={handleSendMessage} disabled={isLoading} />
//           </div>
//         </div>
//       )}
//     </>
//   );
// };

// export default Chatbot;

import React, { useState, useRef, useEffect } from 'react';
import MessageBubble from './MessageBubble';
import MessageInput from './MessageInput';
import LoadingIndicator from './LoadingIndicator';
import TextSelectionHandler from './TextSelectionHandler';
import styles from './Chatbot.module.css';

interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

const Chatbot: React.FC = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [selectedText, setSelectedText] = useState<string | null>(null);
  const [isOpen, setIsOpen] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (isOpen) messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isOpen]);

  const toggleChat = () => setIsOpen(!isOpen);
  const handleTextSelection = (text: string) => setSelectedText(text);

  // Function to handle sending messages
  const handleSendMessage = async (content: string) => {
    // Add user message to chat
    const userMessage: Message = {
      id: Date.now().toString(),
      role: 'user',
      content,
      timestamp: new Date(),
    };
    setMessages(prev => [...prev, userMessage]);
    setIsLoading(true);

    try {
      // Prepare the request payload
      const requestBody: {
        question: string;
        selected_text?: string;
        session_id?: string;
      } = {
        question: content
      };

      if (selectedText) {
        requestBody.selected_text = selectedText;
        // Clear selected text after using it
        setSelectedText(null);
      }

      if (sessionId) {
        requestBody.session_id = sessionId;
      }

      // Import and use the API service
      const { apiService } = await import('../../services/apiService');
      const data = await apiService.query(requestBody);

      // Update session ID if it changed
      if (data.session_id && data.session_id !== sessionId) {
        setSessionId(data.session_id);
      }

      // Add assistant message to chat
      const assistantMessage: Message = {
        id: Date.now().toString(),
        role: 'assistant',
        content: data.answer,
        timestamp: new Date(),
      };

      setMessages(prev => [...prev, assistantMessage]);
    } catch (error) {
      console.error('Error sending message:', error);

      // Add error message to chat
      const errorMessage: Message = {
        id: Date.now().toString(),
        role: 'assistant',
        content: `Error: ${error instanceof Error ? error.message : 'Unknown error'}. Check console for details.`,
        timestamp: new Date(),
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <>
      {/* Floating chat button - using global CSS class to ensure visibility on all pages */}
      <button
        className={`chatbotToggleButton ${isOpen ? 'open' : ''}`}
        onClick={toggleChat}
        aria-label={isOpen ? 'Close chat' : 'Open chat'}
      >
        {isOpen ? '✕' : '💬'}
      </button>

      {/* Chat window - only show when open */}
      {isOpen && (
        <div className={styles.chatbotContainer}>
          <div className={styles.chatbotHeader}>
            <h3>RAG Chatbot</h3>
            <button className={styles.closeButton} onClick={toggleChat} aria-label="Close chat">✕</button>
          </div>

          <div className={styles.chatbotMessages}>
            {messages.length === 0 ? (
              <div className={styles.welcomeMessage}>
                <p>Hello! I'm your RAG Chatbot. Ask me anything about this book.</p>
                <p>Select text on the page to ask questions about it specifically.</p>
              </div>
            ) : (
              messages.map(msg => (
                <MessageBubble key={msg.id} role={msg.role} content={msg.content} timestamp={msg.timestamp} />
              ))
            )}
            {isLoading && <LoadingIndicator />}
            <div ref={messagesEndRef} />
          </div>

          <TextSelectionHandler onTextSelected={handleTextSelection} />

          <div className={styles.chatbotInput}>
            <MessageInput onSendMessage={handleSendMessage} disabled={isLoading} />
          </div>
        </div>
      )}
    </>
  );
};

export default Chatbot;


