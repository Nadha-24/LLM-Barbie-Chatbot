import streamlit as st
import ollama

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Barbie AI Chatbot 💖",
    layout="centered"
)

# -----------------------------
# FULL BARBIE UI CSS
# -----------------------------
st.markdown(
    """
    <style>

    /* Remove Streamlit chrome */
    header, footer, .stToolbar {
        display: none !important;
    }

    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
    }

    /* App background */
    .stApp {
        background: linear-gradient(180deg, #ff4fa3, #ff9acb);
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ff2f92, #ff78b4);
        border-right: none;
    }

    section[data-testid="stSidebar"] * {
        color: white !important;
        font-family: "Poppins", cursive;
    }

    /* Sidebar widgets */
    .stSlider > div {
        background-color: rgba(255,255,255,0.15);
        border-radius: 14px;
        padding: 10px;
    }

    .stButton button {
        background-color: #ff1493;
        color: white;
        border-radius: 20px;
        border: none;
        padding: 10px 16px;
        font-weight: bold;
    }

    .stButton button:hover {
        background-color: #ff69b4;
        transform: scale(1.05);
    }

    /* Title */
    h1 {
        color: white;
        font-family: "Comic Sans MS", "Poppins", cursive;
        text-align: center;
    }

    /* Chat message container */
    .stChatMessage {
        background: none;
        padding: 0;
        margin-bottom: 12px;
    }

    /* USER bubble */
    div[data-testid="stChatMessage"]:has(svg[aria-label="user"]) > div {
        background: #ff69b4;
        color: white;
        padding: 14px 18px;
        border-radius: 20px 20px 5px 20px;
        max-width: 75%;
        box-shadow: 0 4px 10px rgba(0,0,0,0.15);
    }

    /* ASSISTANT bubble */
    div[data-testid="stChatMessage"]:has(svg[aria-label="assistant"]) > div {
        background: #ffd1e8;
        color: #6b003b;
        padding: 14px 18px;
        border-radius: 20px 20px 20px 5px;
        max-width: 75%;
        box-shadow: 0 4px 10px rgba(0,0,0,0.15);
    }

    /* Hide default avatars */
    div[data-testid="stChatMessage"] svg {
        display: none !important;
    }

    /* Custom Barbie avatars */
    div[data-testid="stChatMessage"]:has(svg[aria-label="user"]) > div::before {
        content: "💖 ";
        font-size: 22px;
    }

    div[data-testid="stChatMessage"]:has(svg[aria-label="assistant"]) > div::before {
        content: "✨ ";
        font-size: 22px;
    }

    /* Chat input container */
    div[data-testid="stChatInput"] {
        background-color: #ffe6f2 !important;
        border-radius: 24px !important;
        padding: 6px !important;
    }

    /* Chat input text */
    div[data-testid="stChatInput"] input {
        color: #ff1493 !important;
        background-color: transparent !important;
        font-family: "Poppins", cursive;
        font-size: 16px;
    }

    /* Placeholder */
    div[data-testid="stChatInput"] input::placeholder {
        color: #ff69b4 !important;
        opacity: 0.8;
    }

    /* Sparkles & hearts */
    .sparkle {
        animation: sparkle 1.5s ease-in-out infinite;
        font-size: 20px;
    }

    @keyframes sparkle {
        0% { opacity: 0.3; transform: scale(0.8); }
        50% { opacity: 1; transform: scale(1.2); }
        100% { opacity: 0.3; transform: scale(0.8); }
    }

    .heart {
        color: #ff2f92;
        font-size: 22px;
        animation: float 2s ease-in-out infinite;
    }

    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-6px); }
        100% { transform: translateY(0px); }
    }

    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Title
# -----------------------------
st.title("💖 Barbie AI Chatbot ✨")

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.header("🎀 Barbie Controls")

    model = st.selectbox(
        "Choose Model 💎",
        ["gemma3:1b", "gemma3:4b"]
    )

    temperature = st.slider(
        "Creativity 💕",
        min_value=0.0,
        max_value=1.5,
        value=0.7,
        step=0.1
    )

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# -----------------------------
# Session Memory
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "system",
        "content": (
            "You are Barbie 💖 — confident, kind, stylish, positive, and empowering. "
            "Speak in a bubbly, cheerful tone with sparkles ✨ and hearts 💕. "
            "Always stay in character."
        )
    })

# -----------------------------
# Render Chat History
# -----------------------------
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"], unsafe_allow_html=True)

# -----------------------------
# Chat Input
# -----------------------------
user_input = st.chat_input("Type something fabulous 💬✨")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    response = ollama.chat(
        model=model,
        messages=st.session_state.messages,
        options={"temperature": temperature}
    )

    reply = response["message"]["content"]

    styled_reply = (
        f"{reply}\n\n"
        "<span class='sparkle'>✨✨✨</span> "
        "<span class='heart'>💖</span> "
        "<span class='heart'>💗</span> "
        "<span class='sparkle'>✨✨✨</span>"
    )

    st.session_state.messages.append(
        {"role": "assistant", "content": styled_reply}
    )

    with st.chat_message("assistant"):
        st.markdown(styled_reply, unsafe_allow_html=True)
