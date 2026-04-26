import streamlit as st
from chatbot import chatbot_response
from datetime import datetime
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="SSPU AI Assistant",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

body {
    background: #0b1220;
}

/* MAIN CHAT AREA */
.chat-wrapper {
    max-width: 900px;
    margin: auto;
    padding-bottom: 120px;
}

/* HEADER */
.header {
    text-align: center;
    padding: 20px;
}
.header h1 {
    color: white;
    font-size: 40px;
    margin-bottom: 5px;
}
.header p {
    color: #94a3b8;
    font-size: 16px;
}

/* CHAT BUBBLES */
.user-msg {
    background: linear-gradient(135deg, #2563eb, #1d4ed8);
    color: white;
    padding: 14px 16px;
    border-radius: 18px 18px 4px 18px;
    margin: 10px 0;
    text-align: right;
    max-width: 75%;
    margin-left: auto;
    box-shadow: 0 6px 15px rgba(0,0,0,0.3);
}

.bot-msg {
    background: #1e293b;
    color: white;
    padding: 14px 16px;
    border-radius: 18px 18px 18px 4px;
    margin: 10px 0;
    max-width: 75%;
    box-shadow: 0 6px 15px rgba(0,0,0,0.3);
}

.timestamp {
    font-size: 10px;
    color: #94a3b8;
    margin-top: 5px;
}

/* SIDEBAR */
.sidebar-title {
    font-size: 22px;
    font-weight: bold;
    color: white;
}

.quick-btn {
    background: #1f2937;
    color: white;
    padding: 10px;
    border-radius: 10px;
    margin-bottom: 8px;
    cursor: pointer;
}

/* INPUT BOX */
.stChatInput input {
    background: #111827 !important;
    color: white !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("<h2>🎓 SSPU AI Assistant</h2>", unsafe_allow_html=True)

    if st.button("🆕 New Chat"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    # 👇 PASTE QUICK ACTIONS HERE
    st.markdown("### ⚡ Quick Actions")

    def set_query(text):
        st.session_state.quick = text

    with st.expander("🎓 Admissions", expanded=True):
        st.button("📌 How to apply?", on_click=set_query, args=("How can I get admission?",))
        st.button("📄 Documents", on_click=set_query, args=("What documents are required for admission?",))

    with st.expander("📘 Courses"):
        st.button("📚 Courses", on_click=set_query, args=("What courses are available at SSPU?",))

    with st.expander("💰 Fees"):
        st.button("💸 Fee structure", on_click=set_query, args=("What is the fee structure?",))

    with st.expander("🏠 Hostel"):
        st.button("🏨 Hostel info", on_click=set_query, args=("Tell me about hostel facilities",))

    st.markdown("---")
    st.success("🟢 Online")

# ---------------- HEADER ----------------
st.markdown("""
<div class="header">
    <h1>🎓 SSPU AI Assistant</h1>
    <p>Ask anything about admissions, courses, hostel, fees & campus life</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# quick button input
if "quick" in st.session_state:
    user_input = st.session_state.quick
    del st.session_state.quick
else:
    user_input = st.chat_input("Type your message...")

# ---------------- CHAT LOGIC ----------------
if user_input:
    now = datetime.now().strftime("%H:%M")

    st.session_state.messages.append({
        "role": "user",
        "text": user_input,
        "time": now
    })

    # typing effect
    with st.spinner("SSPU AI is thinking..."):
        time.sleep(0.6)
        response = chatbot_response(user_input)

    st.session_state.messages.append({
        "role": "bot",
        "text": response,
        "time": now
    })

# ---------------- CHAT DISPLAY ----------------
st.markdown("<div class='chat-wrapper'>", unsafe_allow_html=True)

for msg in st.session_state.messages:

    if msg["role"] == "user":
        st.markdown(f"""
        <div class="user-msg">
            🧑 {msg["text"]}
            <div class="timestamp">{msg["time"]}</div>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown(f"""
        <div class="bot-msg">
            🤖 {msg["text"]}
            <div class="timestamp">{msg["time"]}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("""
<hr>
<div style="text-align:center; color:#6b7280; font-size:13px;">
Built using Python • NLP • Streamlit • SSPU AI Assistant
</div>
""", unsafe_allow_html=True)