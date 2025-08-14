import { ChatRequest, ChatResponse } from '../types/chat';
import api from './api';

export const chatApi = {
  /**
   * Send a message to the AI assistant
   */
  sendMessage: async (request: ChatRequest): Promise<ChatResponse> => {
    try {
      const response = await api.post('/api/v1/chat/message', request);
      return response.data;
    } catch (error: any) {
      console.error('Error sending chat message:', error);
      throw new Error(error.response?.data?.detail || 'Failed to send message');
    }
  },

  /**
   * Health check for chat service
   */
  healthCheck: async (): Promise<any> => {
    try {
      const response = await api.get('/api/v1/chat/health');
      return response.data;
    } catch (error: any) {
      console.error('Chat health check failed:', error);
      throw new Error('Chat service is not available');
    }
  }
}; 