// Test script for Qwen API route
// Run with: npx tsx src/app/api/chat/test.ts

import { NextRequest } from 'next/server';

// Mock environment variables for testing
process.env.QWEN_API_KEY = process.env.QWEN_API_KEY || 'test-key';
process.env.QWEN_BASE_URL = process.env.QWEN_BASE_URL || 'https://dashscope.aliyuncs.com/compatible-mode/v1';
process.env.QWEN_MODEL = process.env.QWEN_MODEL || 'qwen2.5-coder';

// Import the route function
import { POST } from './route';

async function testAPI() {
  console.log('🧪 Testing Qwen Chat API Route...\n');

  // Test with missing environment variables
  console.log('1. Testing environment validation...');
  try {
    const mockRequest = {
      json: async () => ({
        messages: [
          {
            role: 'user',
            content: 'Hello, world!'
          }
        ]
      })
    } as unknown as NextRequest;

    const response = await POST(mockRequest);
    const data = await response.json();
    console.log('Response status:', response.status);
    console.log('Response data:', JSON.stringify(data, null, 2));
  } catch (error) {
    console.error('Error during test:', error);
  }

  console.log('\n✅ Test completed. Note: This test will fail without valid QWEN_API_KEY.');
  console.log('To run a real test, ensure your environment variables are set correctly.');
}

// Only run if this file is executed directly
if (require.main === module) {
  testAPI().catch(console.error);
}

export { testAPI };