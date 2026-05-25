import streamlit as st
from dotenv import load_dotenv
from document import load_and_split_pdf
from vectorstore import create_vectorstore
from qa_chain import get_answer

load_dotenv()

st.set_page_config(page_title="DocChat AI", page_icon="📄", layout="centered")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        color: #ffffff !important;
    }

    /* Animated gradient background */
    .stApp {
        background: linear-gradient(-45deg, #0d0221, #1a0533, #0d1b4b, #0a2a1a);
        background-size: 400% 400%;
        animation: gradientShift 12s ease infinite;
    }

    @keyframes gradientShift {
        0%   { background-position: 0% 50%; }
        50%  { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Floating orbs */
    .orb-container {
        position: fixed;
        top: 0; left: 0;
        width: 100%; height: 100%;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }

    .orb {
        position: absolute;
        border-radius: 50%;
        filter: blur(80px);
        opacity: 0.25;
        animation: floatOrb 10s ease-in-out infinite;
    }

    .orb1 {
        width: 400px; height: 400px;
        background: #6366f1;
        top: -100px; left: -100px;
        animation-duration: 12s;
    }

    .orb2 {
        width: 350px; height: 350px;
        background: #ec4899;
        bottom: -80px; right: -80px;
        animation-duration: 15s;
        animation-delay: -4s;
    }

    .orb3 {
        width: 280px; height: 280px;
        background: #8b5cf6;
        top: 50%; left: 50%;
        animation-duration: 18s;
        animation-delay: -8s;
    }

    @keyframes floatOrb {
        0%, 100% { transform: translate(0, 0) scale(1); }
        33%       { transform: translate(40px, -40px) scale(1.1); }
        66%       { transform: translate(-30px, 30px) scale(0.95); }
    }

    /* Hero */
    .hero {
        text-align: center;
        padding: 3rem 1rem 1.5rem;
        animation: fadeSlideDown 0.8s ease both;
    }

    @keyframes fadeSlideDown {
        from { opacity: 0; transform: translateY(-30px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    .hero h1 {
        font-size: 3.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #a78bfa, #ec4899, #60a5fa);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shimmer 4s ease infinite;
        margin-bottom: 0.5rem;
    }

    @keyframes shimmer {
        0%   { background-position: 0% 50%; }
        50%  { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .hero p {
        color: #94a3b8;
        font-size: 1.1rem;
        margin-top: 0;
        animation: fadeSlideDown 0.8s ease 0.2s both;
    }

    /* Glowing card */
    .upload-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(139, 92, 246, 0.4);
        border-radius: 20px;
        padding: 2rem;
        margin: 1.5rem 0;
        backdrop-filter: blur(12px);
        box-shadow: 0 0 40px rgba(99, 102, 241, 0.15);
        animation: fadeSlideDown 0.8s ease 0.3s both;
        transition: box-shadow 0.3s ease;
    }

    .upload-card:hover {
        box-shadow: 0 0 60px rgba(139, 92, 246, 0.3);
    }

    /* Success badge */
    .success-badge {
        display: inline-block;
        background: linear-gradient(135deg, #10b981, #059669);
        color: white;
        padding: 0.45rem 1.4rem;
        border-radius: 999px;
        font-size: 0.9rem;
        font-weight: 600;
        margin: 0.5rem 0 1.5rem;
        box-shadow: 0 0 20px rgba(16, 185, 129, 0.4);
        animation: popIn 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275) both;
    }

    @keyframes popIn {
        from { opacity: 0; transform: scale(0.7); }
        to   { opacity: 1; transform: scale(1); }
    }

    /* Chat messages */
    .stChatMessage {
        border-radius: 14px !important;
        background: rgba(255,255,255,0.05) !important;
        backdrop-filter: blur(8px) !important;
        border: 1px solid rgba(255,255,255,0.08) !important;
        animation: fadeSlideUp 0.3s ease both;
        margin-bottom: 0.5rem !important;
    }

    /* Chat message text */
    .stChatMessage p, .stChatMessage div, .stChatMessage span {
        color: #f1f5f9 !important;
    }

    [data-testid="stChatMessageContent"] p {
        color: #f1f5f9 !important;
        font-size: 0.97rem !important;
        line-height: 1.7 !important;
    }

    /* User bubble */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        background: rgba(99, 102, 241, 0.15) !important;
        border-color: rgba(99, 102, 241, 0.3) !important;
    }

    /* Assistant bubble */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
        background: rgba(139, 92, 246, 0.1) !important;
        border-color: rgba(139, 92, 246, 0.25) !important;
    }

    @keyframes fadeSlideUp {
        from { opacity: 0; transform: translateY(12px); }
        to   { opacity: 1; transform: translateY(0); }
    }

    /* Chat input */
    div[data-testid="stChatInput"] textarea {
        background: #ffffff !important;
        border: 1.5px solid rgba(139, 92, 246, 0.5) !important;
        border-radius: 14px !important;
        color: #000000 !important;
        transition: border-color 0.3s ease, box-shadow 0.3s ease;
    }

    div[data-testid="stChatInput"] textarea::placeholder {
        color: #6b7280 !important;
    }

    div[data-testid="stChatInput"] textarea:focus {
        border-color: #8b5cf6 !important;
        box-shadow: 0 0 20px rgba(139, 92, 246, 0.3) !important;
    }

    /* Divider */
    hr {
        border-color: rgba(139, 92, 246, 0.2) !important;
    }

    /* Spinner */
    .stSpinner > div {
        border-top-color: #3b82f6 !important;
    }

    /* Processing box */
    .processing-box {
        background: linear-gradient(135deg, #1e3a8a, #1d4ed8, #2563eb);
        border: 1px solid rgba(96, 165, 250, 0.4);
        border-radius: 16px;
        padding: 1.5rem 2rem;
        margin: 1rem 0;
        text-align: center;
        box-shadow: 0 0 30px rgba(37, 99, 235, 0.4);
        animation: pulseBorder 2s ease-in-out infinite;
    }

    @keyframes pulseBorder {
        0%, 100% { box-shadow: 0 0 20px rgba(37, 99, 235, 0.4); }
        50%       { box-shadow: 0 0 50px rgba(59, 130, 246, 0.7); }
    }

    .processing-box p {
        color: #ffffff !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        margin: 0.5rem 0 0 !important;
        letter-spacing: 0.02em;
    }

    /* Dots animation */
    .dots span {
        display: inline-block;
        width: 10px; height: 10px;
        margin: 0 4px;
        background: #60a5fa;
        border-radius: 50%;
        animation: bounce 1.2s ease-in-out infinite;
    }

    .dots span:nth-child(2) { animation-delay: 0.2s; }
    .dots span:nth-child(3) { animation-delay: 0.4s; }

    @keyframes bounce {
        0%, 80%, 100% { transform: scale(0.6); opacity: 0.5; }
        40%            { transform: scale(1.2); opacity: 1; }
    }

    /* Progress bar animation */
    .progress-bar-wrap {
        background: rgba(255,255,255,0.15);
        border-radius: 999px;
        height: 6px;
        margin-top: 0.6rem;
        overflow: hidden;
        position: relative;
    }

    .progress-bar-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #60a5fa, #a78bfa, #60a5fa);
        background-size: 200% 100%;
        animation: progressSlide 1.5s linear infinite;
        width: 100%;
    }

    @keyframes progressSlide {
        0%   { background-position: 100% 0; }
        100% { background-position: -100% 0; }
    }


    /* File uploader */
    [data-testid="stFileUploader"] {
        background: rgba(99,102,241,0.05) !important;
        border-radius: 14px !important;
        border: 2px dashed rgba(139, 92, 246, 0.5) !important;
        padding: 1rem !important;
    }

    footer {visibility: hidden;}
    #MainMenu {visibility: hidden;}
</style>

<!-- Floating orbs -->
<div class="orb-container">
    <div class="orb orb1"></div>
    <div class="orb orb2"></div>
    <div class="orb orb3"></div>
</div>
""", unsafe_allow_html=True)

# Hero
st.markdown("""
<div class="hero">
    <h1>✦ DocChat AI</h1>
    <p>Drop a PDF. Ask anything. Get instant answers.</p>
</div>
""", unsafe_allow_html=True)

# Upload card
st.markdown('<div class="upload-card">', unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 4, 1])
with col2:
    uploaded_file = st.file_uploader("", type="pdf", label_visibility="collapsed")
    if not uploaded_file:
        st.markdown("""
        <div style="text-align:center; color:#64748b; font-size:0.9rem; margin-top:-0.5rem;">
            📎 Drag & drop or click to upload a PDF
        </div>
        """, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

if uploaded_file:
    processing = st.empty()
    processing.markdown("""
    <div class="processing-box">
        <div class="dots">
            <span></span><span></span><span></span>
        </div>
        <p>Reading & indexing your document...</p>
        <div class="progress-bar-wrap">
            <div class="progress-bar-fill"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    chunks = load_and_split_pdf(uploaded_file)
    vectorstore = create_vectorstore(chunks)

    processing.empty()

    st.markdown(f"""
    <div style="text-align:center;">
        <span class="success-badge">✓ {uploaded_file.name} ready</span>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if not st.session_state.messages:
        st.markdown("""
        <div style="text-align:center; color:#475569; padding:2rem 0; font-size:0.95rem;">
            💬 Start by asking a question about your document
        </div>
        """, unsafe_allow_html=True)

    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])

    query = st.chat_input("Ask anything about your document...")
    if query:
        st.session_state.messages.append({"role": "user", "content": query})
        st.chat_message("user").write(query)

        with st.spinner("Thinking..."):
            answer = get_answer(vectorstore, query)

        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.chat_message("assistant").write(answer)
