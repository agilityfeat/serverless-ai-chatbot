class ChatBot {
    constructor() {
        this.apiEndpoint = 'YOUR_API_ENDPOINT_HERE'; // Replace with your API Gateway URL
        this.userId = this.generateUserId();
        this.init();
    }

    init() {
        this.messageInput = document.getElementById('messageInput');
        this.sendButton = document.getElementById('sendButton');
        this.messagesContainer = document.getElementById('messages');

        this.sendButton.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });

        this.addMessage('Hello! I\'m your AI assistant. How can I help you today?', 'ai');
    }

    generateUserId() {
        return 'user_' + Math.random().toString(36).substr(2, 9);
    }

    async sendMessage() {
        const message = this.messageInput.value.trim();
        if (!message) return;

        this.addMessage(message, 'user');
        this.messageInput.value = '';
        this.setLoading(true);

        const loadingElement = this.addMessage('Thinking...', 'loading');

        try {
            const response = await fetch(`${this.apiEndpoint}/chat`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    userId: this.userId,
                    message: message
                })
            });

            const data = await response.json();
            
            if (response.ok) {
                this.removeMessage(loadingElement);
                this.addMessage(data.aiResponse, 'ai');
            } else {
                this.removeMessage(loadingElement);
                this.addErrorMessage(data.error || 'Something went wrong');
            }
        } catch (error) {
            this.removeMessage(loadingElement);
            this.addErrorMessage('Failed to connect to the server');
        }

        this.setLoading(false);
    }

    addMessage(text, type) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${type === 'user' ? 'user-message' : type === 'loading' ? 'loading' : 'ai-message'}`;
        
        if (type === 'ai') {
            messageDiv.innerHTML = this.formatText(text);
        } else {
            messageDiv.textContent = text;
        }
        
        this.messagesContainer.appendChild(messageDiv);
        this.messagesContainer.scrollTop = this.messagesContainer.scrollHeight;
        
        return messageDiv;
    }

    formatText(text) {
        return text
            .replace(/\n/g, '<br>')
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/g, '<em>$1</em>')
            .replace(/`(.*?)`/g, '<code>$1</code>')
            .replace(/```([\s\S]*?)```/g, '<pre><code>$1</code></pre>');
    }

    removeMessage(element) {
        if (element && element.parentNode) {
            element.parentNode.removeChild(element);
        }
    }

    addErrorMessage(text) {
        const errorDiv = document.createElement('div');
        errorDiv.className = 'error-message';
        errorDiv.textContent = `Error: ${text}`;
        
        this.messagesContainer.appendChild(errorDiv);
        this.messagesContainer.scrollTop = this.messagesContainer.scrollHeight;
    }

    setLoading(isLoading) {
        this.sendButton.disabled = isLoading;
        this.messageInput.disabled = isLoading;
    }
}

document.addEventListener('DOMContentLoaded', () => {
    new ChatBot();
});