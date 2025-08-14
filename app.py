import streamlit as st
import requests

# Valid users and their credentials
VALID_USERS = {
    "admin": {"password": "admin123", "role": "admin"},
    "anaolivares": {"password": "medicoestetica", "role": "medico"},
    "gemamarfil": {"password": "medicoestetica", "role": "medico"},
    "recepcion": {"password": "recepcion123", "role": "recepcion"},
}

def check_authentication():
    """Check if user is authenticated"""
    return st.session_state.get("authenticated", False)

def login_form():
    """Display login form"""
    st.markdown("""
    <div style="display: flex; justify-content: center; align-items: center; height: 60vh;">
        <div style="background: rgba(255, 255, 255, 0.1); backdrop-filter: blur(20px); 
                    border-radius: 20px; padding: 3rem; border: 1px solid rgba(255, 255, 255, 0.2);
                    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3); max-width: 400px; width: 100%;
                    text-align: center;">
            <h2 style="color: #00d4aa; margin-bottom: 2rem;">🔐 Login</h2>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        with st.form("login_form"):
            st.markdown("### Acceso al Sistema")
            username = st.text_input("👤 Usuario", placeholder="Ingresa tu usuario")
            password = st.text_input("🔑 Contraseña", type="password", placeholder="Ingresa tu contraseña")
            login_button = st.form_submit_button("🚀 Ingresar", use_container_width=True)
            
            if login_button:
                if username in VALID_USERS and VALID_USERS[username]["password"] == password:
                    st.session_state.authenticated = True
                    st.session_state.username = username
                    st.session_state.user_role = VALID_USERS[username]["role"]
                    st.success(f"¡Bienvenido/a {username}!")
                    st.rerun()
                else:
                    st.error("❌ Usuario o contraseña incorrectos")

def logout():
    """Logout function"""
    st.session_state.authenticated = False
    st.session_state.username = None
    st.session_state.user_role = None
    if "messages" in st.session_state:
        st.session_state.messages = []
    st.rerun()

# Initialize session state
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "username" not in st.session_state:
    st.session_state.username = None
if "user_role" not in st.session_state:
    st.session_state.user_role = None
if "messages" not in st.session_state:
    st.session_state.messages = []

def get_ai_response(prompt: str) -> str:
    """
    Send user prompt to AI webhook and return response.
    Requires WEBHOOK_URL to be configured in secrets.toml
    """
    try:
        webhook_url = st.secrets["WEBHOOK_URL"]
    except (KeyError, AttributeError):
        return "⚠️ Webhook URL not configured. Please add WEBHOOK_URL to .streamlit/secrets.toml"
    
    # Prepare headers
    headers = {"Content-Type": "text/plain"}
    
    # Add optional token authentication if configured
    try:
        webhook_token = st.secrets["WEBHOOK_TOKEN"]
        headers["Authorization"] = f"Bearer {webhook_token}"
    except (KeyError, AttributeError):
        pass  # No token configured, continue without auth
    
    try:
        # Send POST request to webhook
        response = requests.post(
            webhook_url,
            data=prompt,
            headers=headers,
            timeout=30
        )
        
        response.raise_for_status()
        
        # Return response text directly
        return response.text.strip()
                
    except requests.exceptions.Timeout:
        return "⚠️ Request timed out. The AI service might be busy. Please try again."
    except requests.exceptions.ConnectionError:
        return "⚠️ Unable to connect to AI service. Please check your internet connection."
    except requests.exceptions.HTTPError as e:
        return f"⚠️ AI service returned an error: {e.response.status_code}. Please try again."
    except requests.exceptions.RequestException as e:
        return f"⚠️ Network error occurred: {str(e)}. Please try again."
    except Exception as e:
        return f"⚠️ Unexpected error: {str(e)}. Please try again."

# Basic app configuration
st.set_page_config(
    page_title="Asistente Ana Olivares",
    page_icon="👩‍⚕️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Authentication check - if not authenticated, show login form
if not check_authentication():
    login_form()
    st.stop()

# If authenticated, show logout button in sidebar and user info
with st.sidebar:
    st.success(f"👤 **{st.session_state.username}**")
    st.info(f"🏷️ Rol: **{st.session_state.user_role}**")
    if st.button("🚪 Cerrar Sesión", use_container_width=True):
        logout()

# Clean, simple CSS following Streamlit best practices
st.markdown("""
<style>
/* Modern dark theme */
.stApp {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%) !important;
}

/* Header styling */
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

.status-dot {
    height: 12px !important;
    width: 12px !important;
    background: #00d4aa !important;
    border-radius: 50% !important;
    display: inline-block !important;
    margin-right: 10px !important;
    animation: pulse 2s infinite !important;
}

@keyframes pulse {
    0% { opacity: 1; }
    50% { opacity: 0.5; }
    100% { opacity: 1; }
}

.header-title {
    color: #00d4aa !important;
    font-size: 24px !important;
    font-weight: bold !important;
}

/* Welcome message */
.welcome-container {
    background: rgba(255, 255, 255, 0.1) !important;
    backdrop-filter: blur(20px) !important;
    border-radius: 20px !important;
    padding: 2rem !important;
    margin: 2rem auto !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3) !important;
    max-width: 600px !important;
    text-align: center !important;
    color: #eee !important;
}

/* Enhanced chat messages */
[data-testid="stChatMessage"] {
    background: rgba(255, 255, 255, 0.15) !important;
    backdrop-filter: blur(10px) !important;
    border-radius: 15px !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2) !important;
    margin: 1rem 0 !important;
}

/* User messages with gradient */
[data-testid="stChatMessage"][data-testid*="user"] {
    background: linear-gradient(135deg, #00d4aa, #007c88) !important;
}
</style>
""", unsafe_allow_html=True)

# Header with user info
user_display = f"{st.session_state.username} ({st.session_state.user_role})"
st.markdown(f"""
<div class="header-container">
    <div style="display: flex; justify-content: space-between; align-items: center; width: 100%;">
        <div>
            <span class="status-dot"></span>
            <span class="header-title">🤖 Asistente Ana Olivares</span>
        </div>
        <div style="color: #00d4aa; font-size: 14px; font-weight: bold;">
            👤 {user_display}
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Welcome message when no chat history
if not st.session_state.messages:
    # Personalized welcome message based on user role
    role_messages = {
        "admin": "👨‍💼 Bienvenido Administrador. Tienes acceso completo al sistema.",
        "medico": "👩‍⚕️ Bienvenida Doctora. Puedes realizar consultas médicas especializadas.",
        "recepcion": "🏥 Bienvenida al área de recepción. Puedes ayudar con consultas generales."
    }
    
    welcome_msg = role_messages.get(st.session_state.user_role, "👋 Bienvenido al sistema.")
    
    st.markdown(f"""
    <div class="welcome-container">
        <h2>👋 Asistente Ana Olivares</h2>
        <p><strong>{welcome_msg}</strong></p>
        <p>Comienza la conversación escribiendo un mensaje!</p>
    </div>
    """, unsafe_allow_html=True)

# Chat input
if prompt := st.chat_input("💭 Type your message..."):
    # Add user message to history immediately
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Show user message right away
    with st.chat_message("user"):
        st.write(prompt)
    
    # Create placeholder for AI response with thinking indicator
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # Show thinking indicator
        with message_placeholder:
            with st.spinner("🧠 Pensando..."):
                response = get_ai_response(prompt)
        
        # Replace thinking indicator with actual response
        message_placeholder.write(response)
        
        # Add AI response to history
        st.session_state.messages.append({"role": "assistant", "content": response})