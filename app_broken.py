import streamlit as st
import requests
import time

# Initialize session state for chat messages
if "messages" not in st.session_state:
    st.session_state.messages = []

def get_ai_response(prompt: str) -> str:
    """
    Simulate AI response with delay for testing.
    Later will be replaced with actual webhook call.
    """
    try:
        # Simulate network delay
        time.sleep(2)
        
        # Return hardcoded response for testing
        responses = [
            f"This is a simulated AI response to: '{prompt}'",
            f"I understand you said: '{prompt}'. Here's my response!",
            f"Thanks for your message: '{prompt}'. I'm just a simulation for now.",
            f"Interesting question about: '{prompt}'. Let me think about that..."
        ]
        
        # Return different responses based on prompt length
        if len(prompt) > 20:
            return responses[3]
        elif "hello" in prompt.lower():
            return "Hello! How can I help you today?"
        else:
            return responses[0]
            
    except Exception as e:
        return f"⚠️ Sorry, I encountered an error: {str(e)}. Please try again."

# Basic app configuration
st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# Modern elegant styling
st.markdown("""
<style>
/* Modern gradient background */
.stApp {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%) !important;
    min-height: 100vh !important;
}

/* Chat container with glassmorphism effect */
.chat-container {
    background: rgba(255, 255, 255, 0.1) !important;
    backdrop-filter: blur(20px) !important;
    border-radius: 20px !important;
    padding: 2rem !important;
    margin: 1rem auto !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3) !important;
    max-width: 800px !important;
    text-align: center !important;
}

/* Modern chat bubbles - Fixed width and responsive */
[data-testid="stChatMessage"] {
    background: rgba(255, 255, 255, 0.15) !important;
    border-radius: 18px !important;
    padding: 1.2rem !important;
    margin: 1rem auto !important;
    border: 1px solid rgba(255, 255, 255, 0.3) !important;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2) !important;
    backdrop-filter: blur(10px) !important;
    width: 90% !important;
    max-width: 800px !important;
    min-height: 60px !important;
    display: flex !important;
    align-items: center !important;
}

/* Chat message content wrapper */
[data-testid="stChatMessage"] > div {
    width: 100% !important;
    display: flex !important;
    align-items: center !important;
}

/* Chat message text content */
[data-testid="stChatMessage"] p, 
[data-testid="stChatMessage"] div {
    margin: 0 !important;
    word-wrap: break-word !important;
    width: 100% !important;
}

/* User messages with accent color - same consistent width */
[data-testid="stChatMessage"][data-testid*="user"] {
    background: linear-gradient(135deg, #00d4aa, #007c88) !important;
}

/* Responsive design for smaller screens */
@media (max-width: 768px) {
    [data-testid="stChatMessage"] {
        width: 95% !important;
        padding: 1rem !important;
    }
}

@media (max-width: 480px) {
    [data-testid="stChatMessage"] {
        width: 98% !important;
        padding: 0.8rem !important;
        min-height: 50px !important;
    }
}

/* Header with modern styling */
.header-container {
    background: rgba(255, 255, 255, 0.1) !important;
    backdrop-filter: blur(20px) !important;
    border-radius: 15px !important;
    padding: 1.5rem !important;
    margin-bottom: 2rem !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3) !important;
    text-align: center !important;
}

.header {
    font-size: 28px !important;
    font-weight: 700 !important;
    background: linear-gradient(135deg, #00d4aa, #ffffff) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    background-clip: text !important;
    margin: 0 !important;
}

/* Animated status dot */
.status-dot {
    height: 14px !important;
    width: 14px !important;
    background: linear-gradient(45deg, #00d4aa, #00ff88) !important;
    border-radius: 50% !important;
    display: inline-block !important;
    margin-right: 12px !important;
    animation: pulse-glow 2s ease-in-out infinite !important;
    box-shadow: 0 0 10px #00d4aa !important;
}

/* Enhanced pulse animation */
@keyframes pulse-glow {
    0%, 100% { 
        transform: scale(1);
        box-shadow: 0 0 10px #00d4aa;
    }
    50% { 
        transform: scale(1.1);
        box-shadow: 0 0 20px #00d4aa, 0 0 30px #00d4aa;
    }
}

/* Modern chat input */
[data-testid="stChatInput"] {
    background: rgba(255, 255, 255, 0.1) !important;
    border-radius: 25px !important;
    border: 2px solid rgba(0, 212, 170, 0.5) !important;
    backdrop-filter: blur(10px) !important;
}

[data-testid="stChatInput"] input {
    background: transparent !important;
    color: #eee !important;
    border: none !important;
}

/* Scrollbar styling */
.chat-container::-webkit-scrollbar {
    width: 8px;
}

.chat-container::-webkit-scrollbar-track {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 10px;
}

.chat-container::-webkit-scrollbar-thumb {
    background: linear-gradient(135deg, #00d4aa, #007c88);
    border-radius: 10px;
}

/* Typing indicator enhancement */
[data-testid="stSpinner"] {
    color: #00d4aa !important;
}

/* Hide empty containers */
[data-testid="stVerticalBlock"]:empty {
    display: none !important;
}

/* Hide Streamlit default padding and improve layout */
.block-container {
    padding-top: 2rem !important;
    max-width: 100% !important;
    padding-left: 1rem !important;
    padding-right: 1rem !important;
}

/* Ensure consistent spacing for all elements */
.stApp > div {
    max-width: 100% !important;
}

/* Welcome message styling */
.welcome-message {
    text-align: center;
    color: rgba(255, 255, 255, 0.7) !important;
    padding: 2rem;
}

.welcome-message h3 {
    color: #00d4aa !important;
    margin-bottom: 1rem;
}
</style>
""", unsafe_allow_html=True)

# Modern header container
st.markdown("""
<div class="header-container">
    <div style="display: flex; align-items: center; justify-content: center;">
        <div class="status-dot"></div>
        <div class="header">🤖 AI Assistant</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Initialize chat history display  
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="👤" if message["role"] == "user" else "🤖"):
        st.write(message["content"])

# Show welcome message only if no messages exist
if len(st.session_state.messages) == 0:
    st.markdown("""
    <div class="chat-container">
        <div class="welcome-message">
            <h3>👋 Welcome to AI Assistant</h3>
            <p>Start a conversation by typing a message below!</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Accept user input
if prompt := st.chat_input("💭 Type your message..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message immediately (not duplicated because it's new)
    with st.chat_message("user", avatar="👤"):
        st.write(prompt)
    
    # Generate and display assistant response with thinking indicator
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("🧠 Thinking..."):
            try:
                response = get_ai_response(prompt)
                st.write(response)
                # Add AI response to history
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                error_msg = "⚠️ Sorry, I'm having trouble right now. Please try again."
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})