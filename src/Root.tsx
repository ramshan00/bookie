import React from 'react';
import Chatbot from './components/Chatbot/Chatbot';

// Root component that renders once in the entire app
const Root = ({children}) => {
  return (
    <>
      {children}
      <Chatbot />
    </>
  );
};

export default Root;