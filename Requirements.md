Project Specification: AI Chatbot with Streamlit
1. Project Overview
The goal is to create a web-based chat interface using the Python library Streamlit. This interface will allow a user to send a query to an AI assistant, which is connected via a webhook. The application should visually mimic the provided screenshot, including features like chat bubbles, avatars, and a real-time "thinking" indicator while awaiting the AI's response.

2. Core Components & UI/UX
The application should be built with the following components and layout:
Header:
A static header at the top of the chat window.
It must contain a title (e.g., "AI Assistant").
Include a green circular icon to the left of the title to indicate an "Online" status.
Use st.columns to position the status icon and title side-by-side.
Chat History:
This is the main area where the conversation is displayed.
Messages should be stored in Streamlit's st.session_state to persist across user interactions.
Each message in the history must be displayed using st.chat_message, assigning a role of either "user" or "assistant".
Assistant messages: Should be left-aligned and feature an avatar (e.g., a robot emoji 🤖 or a custom image URL).
User messages: Should be right-aligned.
Thinking Indicator:
While the application is waiting for a response from the webhook, a "thinking" or "typing" indicator must be displayed.
This should be implemented using st.spinner within the assistant's chat message block. The spinner text should say something like "Thinking...".
User Input:
A text input box must be fixed to the bottom of the screen for the user to type their message.
Use st.chat_input for this.
The placeholder text should be customizable (e.g., "Type your message...").
3. Functional Requirements
State Management: The entire conversation history must be stored in st.session_state.messages. Each entry in this list should be a dictionary, for example: {"role": "user", "content": "Hello, world!"}.
Workflow:
The application starts, and any pre-existing messages in st.session_state are displayed.
The user types a message in the st.chat_input box and hits Enter.
The user's message is immediately appended to st.session_state.messages and displayed on the screen.
The application then calls the AI webhook with the user's prompt.
While waiting for the webhook, the Thinking Indicator is displayed.
The webhook returns a response.
The AI's response is appended to st.session_state.messages and displayed on the screen.
Webhook Integration:
Create a Python function, let's call it get_ai_response(user_prompt), that handles the API call.
This function must use the requests library to send an HTTP POST request to the specified webhook URL.
The user's prompt should be sent in the request body, likely as JSON.
The function will wait for the response, parse the AI's message from the JSON payload, and return it as a string.
4. Styling (Custom CSS)
To achieve the specific look from the screenshot (e.g., gray background, specific chat bubble colors), inject custom CSS into the Streamlit application.
Use st.markdown("""<style>...</style>""", unsafe_allow_html=True).
Provide CSS to:
Set the background color of the main application.
Style the chat message bubbles (e.g., background-color, border-radius).
Style the header.
Example CSS to provide:

CSS
/* Main app background */
[data-testid="stAppViewContainer"] > .main {
    background-color: #f5f5f5;
}

/* Chat bubble styling */
[data-testid="stChatMessage"] {
    background-color: #ffffff;
    border-radius: 10px;
    padding: 1rem;
    box-shadow: 0 2px 4px rgba(0,0,0,0.05);
}

/* Header styling */
.header {
    font-size: 24px;
    font-weight: bold;
    display: flex;
    align-items: center;
}
.status-dot {
    height: 12px;
    width: 12px;
    background-color: #28a745; /* Green */
    border-radius: 50%;
    display: inline-block;
    margin-right: 10px;
}
5. Implementation Tasks (for the AI Assistant)
Here are the specific, sequential tasks to build the application.

Task 1: Basic App Setup
Import streamlit.
Initialize st.session_state.messages as an empty list if it doesn't already exist.
Set up the title and header using st.markdown.
Create a loop that iterates through st.session_state.messages and displays each message using st.chat_message.
Task 2: Implement User Input
Add st.chat_input to capture the user's prompt.
When a prompt is received, append it to st.session_state.messages with the role "user" and re-run the app to display it.
Task 3: Create the Webhook Function
Import the requests and time libraries.
Define a function get_ai_response(prompt: str) -> str.
Inside this function, simulate a network delay with time.sleep() and return a hardcoded response for testing (e.g., "This is a response from the AI.").
(Note: The final version will replace the simulation with an actual requests.post call to the webhook URL).
Task 4: Integrate AI Response with Thinking Indicator
After the user's message is displayed, create an assistant chat message block: with st.chat_message("assistant", avatar="🤖"):.
Inside this block, create a spinner: with st.spinner("Thinking..."):.
Call your get_ai_response() function from within the spinner.
Once the function returns a response, display it using st.write() and append the response to st.session_state.messages with the role "assistant".