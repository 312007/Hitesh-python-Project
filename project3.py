import tkinter as tk
from tkinter import scrolledtext
import random

# --- Knowledge Base for Chatbot Responses ---
# The keys are keywords/messages, and the values are lists of possible responses.
# The bot will choose a random response from the list.
knowledge_base = {
    "hello": ["Hello! How can I help you?", "Hi there!", "Hey! What's up?"],
    "how are you": ["I'm doing great, thanks for asking!", "Feeling like a bot should-awesome!", "All good, thanks for asking!"],
    "what is your name": ["My name is Pybot.", "You can call me Pybot!", "I'm Pybot, your assistant."],
    "who are you": ["I am a simple chatbot programmed in Python.", "I'm your friendly Pybot assistant!"],
    "bye": ["Goodbye, See you later!", "Byel have a nice day!"],
    "default": ["Sorry, I don't understand that.", "Can you rephrase that?", "I'm not sure how to answer that."]
}

# --- Core Logic Functions ---

def get_response(user_msg):
    """
    Checks the user message against the knowledge base and returns a response.
    Returns a 'default' response if no keyword is found.
    """
    user_msg = user_msg.lower().strip()
    
    # Check for keywords in the user message
    for key, responses in knowledge_base.items():
        if key in user_msg:
            return random.choice(responses)
    
    # Return a default response if no matching keyword is found
    return random.choice(knowledge_base["default"])

def send_message():
    """
    Handles sending the user message, getting the bot response,
    and updating the chat window.
    """
    # 1. Get user message from the entry box
    user_msg = entry_box.get().strip()
    
    # 2. Check if the message is empty and return if it is
    if not user_msg:
        return

    # 3. Clear the input box after reading the message
    entry_box.delete(0, tk.END)

    # 4. Display the user message
    chat_window.insert(tk.END, f"You: {user_msg}\n", "user")
    
    # 5. Get the bot's response
    bot_msg = get_response(user_msg)
    
    # 6. Display the bot message
    chat_window.insert(tk.END, f"Bot: {bot_msg}\n", "bot")
    
    # 7. Auto-scroll to the end
    chat_window.see(tk.END)

# --- GUI Setup ---

# Initialize the main window
root = tk.Tk()
root.title("Pybot-chatbot")
root.geometry("450x450") # Set initial window size

# 1. Chat Window (ScrolledText for displaying conversation)
chat_window = scrolledtext.ScrolledText(
    root, 
    wrap=tk.WORD, 
    width=50, 
    height=20,
    font=("Arial", 12)
)
chat_window.pack(pady=10)
# Make the chat window read-only
chat_window.config(state=tk.DISABLED) 

# Tag configurations for different text styles
chat_window.tag_config("bot", foreground="green") # Bot messages in green
chat_window.tag_config("user", foreground="blue") # User messages in blue

# Re-enable for initial bot message (optional)
chat_window.config(state=tk.NORMAL)
chat_window.insert(tk.END, "Bot: Hello! I'm Pybot, your assistant. How can I help you?\n", "bot")
chat_window.config(state=tk.DISABLED) # Disable again

# 2. Entry Box (for user input)
entry_box = tk.Entry(
    root, 
    width=30, 
    font=("Arial", 14)
)
entry_box.pack(pady=5, side=tk.LEFT, padx=(5, 0))

# Bind the Enter key to the send_message function
root.bind('<Return>', lambda event: send_message())

# 3. Send Button
send_btn = tk.Button(
    root, 
    text="Send", 
    command=send_message, 
    width=10, 
    bg="lightblue"
)
send_btn.pack(pady=5, side=tk.LEFT, padx=(5, 5))

# Start the Tkinter event loop
root.mainloop()