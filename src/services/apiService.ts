// This service is already implemented in the Chatbot component
// Creating a standalone service file for API calls

interface QueryRequest {
  question: string;
  selected_text?: string;
  session_id?: string;
}

interface QueryResponse {
  answer: string;
  session_id: string;
  source_references?: Array<{
    title: string;
    url: string;
    relevance_score: number;
  }>;
}

class ApiService {
  private baseUrl: string;

  constructor() {
    // Get base URL from environment or use default
    // In Docusaurus, we'll use the custom field from the config
    if (typeof window !== 'undefined') {
      // Browser context
      const docusaurusConfig = (window as any).__docusaurus?.siteConfig?.customFields?.apiBaseUrl;
      this.baseUrl = docusaurusConfig || 'http://localhost:8000/api';
    } else {
      // Server/Build context fallback
      this.baseUrl = 'http://localhost:8000/api';
    }
  }

  async query(request: QueryRequest): Promise<QueryResponse> {
    const response = await fetch(`${this.baseUrl}/query`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(request)
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return response.json();
  }
}

export const apiService = new ApiService();
export type { QueryRequest, QueryResponse };