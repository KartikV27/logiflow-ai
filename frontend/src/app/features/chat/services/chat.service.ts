import { Injectable, Inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface MessageRequest {
  conversation_id?: string;
  content: string;
}

export interface MessageResponse {
  message_id: string;
  conversation_id: string;
  role: 'user' | 'assistant' | 'system';
  content: string;
  timestamp: string;
}

export interface ConversationSummary {
  conversation_id: string;
  title: string;
  last_message_at: string;
}

@Injectable({
  providedIn: 'root'
})
export class ChatService {
  private apiUrl = 'http://localhost:8000/api/v1/chat';

  constructor(@Inject(HttpClient) private http: HttpClient) { }

  sendMessage(content: string, conversationId?: string): Observable<MessageResponse> {
    const payload: MessageRequest = { content, conversation_id: conversationId };
    return this.http.post<MessageResponse>(`${this.apiUrl}/message`, payload);
  }

  getConversations(): Observable<ConversationSummary[]> {
    return this.http.get<ConversationSummary[]>(`${this.apiUrl}/conversations`);
  }

  getMessages(conversationId: string): Observable<MessageResponse[]> {
    return this.http.get<MessageResponse[]>(`${this.apiUrl}/conversations/${conversationId}`);
  }
}
