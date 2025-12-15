import React from 'react';
import MDXComponents from '@theme-original/MDXComponents';
import Chatbot from '../components/Chatbot/Chatbot';

type MDXComponentsObject = typeof MDXComponents;

const CustomMDXComponents: MDXComponentsObject = {
  ...MDXComponents,
  Chatbot,
};

export default CustomMDXComponents;