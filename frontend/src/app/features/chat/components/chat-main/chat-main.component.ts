import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ChatService, ConversationSummary, MessageResponse } from '../../services/chat.service';
import { AuthService } from '../../../../core/auth/auth.service';

@Component({
  selector: 'app-chat-main',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './chat-main.component.html',
  styleUrls: ['./chat-main.component.css']
})
export class ChatMainComponent implements OnInit {
  conversations: ConversationSummary[] = [];
  messages: MessageResponse[] = [];
  currentConversationId: string | null = null;
  newMessage = '';
  loading = false;
  envName = 'Logistics AI';

  constructor(
    private chatService: ChatService,
    private authService: AuthService
  ) {}

  ngOnInit() {
    this.loadConversations();
  }

  loadConversations() {
    this.chatService.getConversations().subscribe(data => {
      this.conversations = data;
    });
  }

  selectConversation(id: string) {
    this.currentConversationId = id;
    this.loading = true;
    this.chatService.getMessages(id).subscribe(data => {
      this.messages = data;
      this.loading = false;
      this.scrollToBottom();
    });
  }

  startNewChat() {
    this.currentConversationId = null;
    this.messages = [];
  }

  sendMessage() {
    if (!this.newMessage.trim()) return;

    // Optimistic UI update (optional, but skipping for simplicity vs accuracy)
    
    // Add temp user message
    const tempMsg: MessageResponse = {
        message_id: 'temp',
        conversation_id: this.currentConversationId || '',
        role: 'user',
        content: this.newMessage,
        timestamp: new Date().toISOString()
    };
    this.messages.push(tempMsg);
    
    const content = this.newMessage;
    this.newMessage = '';
    this.loading = true;
    this.scrollToBottom();

    this.chatService.sendMessage(content, this.currentConversationId || undefined)
      .subscribe({
        next: (response) => {
          this.loading = false;
          // If this was a new chat, we now have an ID
          if (!this.currentConversationId) {
            this.currentConversationId = response.conversation_id;
            this.loadConversations(); // refresh list to see new title
          }
           // Replace temp message or just append response?
           // Ideally we'd replace, but appending acts as confirmation.
           this.messages.push(response);
           this.scrollToBottom();
        },
        error: (err) => {
          this.loading = false;
          // TODO: handle error (toast)
          console.error(err);
        }
      });
  }

  logout() {
    this.authService.logout();
  }

  private scrollToBottom() {
    setTimeout(() => {
      const element = document.getElementById('message-container');
      if (element) {
        element.scrollTop = element.scrollHeight;
      }
    }, 100);
  }
}
