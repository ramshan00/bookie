import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.
 */
const sidebars: SidebarsConfig = {
  // Textbook sidebar following the 13-week curriculum structure
  textbookSidebar: [
    {
      type: 'category',
      label: 'Course Overview',
      items: ['intro', 'prerequisites/setup'],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 1: The Robotic Nervous System (ROS 2)',
      items: [
        'module-1/week-3/ros2-architecture',
        'module-1/week-4/python-integration',
        'module-1/week-5/urdf-humanoid',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 2: The Digital Twin (Gazebo & Unity)',
      items: [
        'module-2/week-6/physics-simulation',
        'module-2/week-7/sensor-simulation',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 3: The AI-Robot Brain (NVIDIA Isaac)',
      items: [
        'module-3/week-8/isaac-sim',
        'module-3/week-9/vslam-navigation',
        'module-3/week-10/nav2-bipedal',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language-Action (VLA)',
      items: [
        'module-4/week-11/voice-commands',
        'module-4/week-12/llm-planning',
        'module-4/week-13/capstone-project',
      ],
      collapsed: false,
    },
    {
      type: 'category',
      label: 'Resources',
      items: [
        'resources/glossary',
        'resources/additional-reading',
        'resources/hardware-requirements',
      ],
      collapsed: true,
    },
  ],
};

export default sidebars;
