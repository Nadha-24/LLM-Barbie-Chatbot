import streamlit as st
import ollama

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Local AI Chatbot",
    layout="centered"
)

st.title("🧠 Local AI Chatbot")

# -----------------------------
# Sidebar Controls
# -----------------------------
with st.sidebar:
    st.header("⚙️ Settings")

    model = st.selectbox(
        "Choose model",
        ["gemma3:1b"]
    )

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.5,
        value=0.7,
        step=0.1
    )

    if st.button("🧹 Clear chat"):
        st.session_state.messages = []
        st.rerun()

# -----------------------------
# Session State Initialization
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "user",
            "content": (
                "INSTRUCTIONS (FOLLOW STRICTLY):\n"
                "1. First output a section titled 'Reasoning Summary' with 2–3 concise bullet points.\n"
                "2. Then output a section titled 'Final Answer'.\n"
                "3. The Final Answer MUST be exactly 4 lines.\n"
                "4. Use technical jargon, domain-specific terminology, and a professional tone.\n"
                "5. Do NOT reveal internal chain-of-thought.\n"
            )
        }
    ]

# -----------------------------
# Render Chat History
# -----------------------------
for msg in st.session_state.messages:
    # Hide the instruction message from UI
    if msg["content"].startswith("INSTRUCTIONS"):
        continue

    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# -----------------------------
# Chat Input
# -----------------------------
user_input = st.chat_input("Type your message")

if user_input:
    # Append user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    # Call Ollama
    try:
        response = ollama.chat(
            model=model,
            messages=st.session_state.messages,
            options={"temperature": temperature}
        )

        reply = response["message"]["content"]

    except Exception as e:
        reply = f"❌ Ollama Error: {str(e)}"

    # Append assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    with st.chat_message("assistant"):
        st.write(reply)
