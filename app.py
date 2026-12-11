
import streamlit as st

from chatbot.answer_generator import generate_answer

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Industrial Chatbot",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. PROFESSIONAL INDUSTRIAL THEME
# ============================================================

st.markdown("""
<style>

/* ---------- MAIN DASHBOARD ---------- */

.stApp {
    background-color: #0B1220;
    color: #F8FAFC;
}

/* Main headings */
h1, h2, h3, h4 {
    color: #FFFFFF !important;
}

/* Main dashboard paragraphs */
[data-testid="stAppViewContainer"] p,
[data-testid="stAppViewContainer"] li {
    color: #E2E8F0;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background-color: #111C2E;
    border-right: 1px solid #26364D;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}

/* ---------- PROJECT TITLE ---------- */

.main-title {
    font-size: 36px;
    font-weight: 800;
    color: #FFFFFF !important;
    margin-bottom: 8px;
}

.subtitle {
    font-size: 16px;
    color: #CBD5E1 !important;
    margin-bottom: 24px;
}

/* ---------- SYSTEM STATUS ---------- */

.status-box {
    background-color: #142A2A;
    border: 1px solid #23645A;
    border-radius: 10px;
    padding: 14px 18px;
    color: #6EE7B7 !important;
    font-weight: 600;
    margin-bottom: 20px;
}

/* ---------- INFORMATION BOX ---------- */

[data-testid="stAlert"] {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #111827 !important;
}

/* ---------- CHAT MESSAGES ---------- */

[data-testid="stChatMessage"] {
    background-color: #172438 !important;
    border: 1px solid #33465F !important;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Chat message content */
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li {
    color: #F8FAFC !important;
}

/* ---------- QUESTION INPUT BOX ---------- */

/* Outer input container */
[data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
    border: 2px solid #60A5FA !important;
    border-radius: 14px !important;
    opacity: 1 !important;
}

/* Input form and inner containers */
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] form {
    background-color: #FFFFFF !important;
}

/* Actual typing area */
[data-testid="stChatInput"] textarea {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    -webkit-text-fill-color: #111827 !important;
    caret-color: #111827 !important;
    opacity: 1 !important;
    font-size: 16px !important;
}

/* Placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
    opacity: 1 !important;
}

/* Focus effect */
[data-testid="stChatInput"]:focus-within {
    border-color: #2563EB !important;
    box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.2);
}

/* Send button */
[data-testid="stChatInput"] button {
    background-color: #FFFFFF !important;
    color: #2563EB !important;
    opacity: 1 !important;
}

/* Send icon */
[data-testid="stChatInput"] button svg {
    color: #2563EB !important;
    fill: #2563EB !important;
}

/* ---------- SIDEBAR CLEAR BUTTON ---------- */

.stButton button {
    background-color: #2563EB !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
    padding: 10px !important;
}

.stButton button p,
.stButton button span {
    color: #FFFFFF !important;
}

.stButton button:hover {
    background-color: #1D4ED8 !important;
}

/* ---------- DOCUMENT SOURCES ---------- */

[data-testid="stCaptionContainer"] p {
    color: #93C5FD !important;
}

/* ---------- LOADING SPINNER ---------- */

[data-testid="stSpinner"] p {
    color: #FFFFFF !important;
}

/* ---------- DIVIDERS ---------- */

hr {
    border-color: #334155 !important;
}

/* ---------- FOOTER ---------- */

.footer {
    color: #94A3B8 !important;
    font-size: 12px;
    text-align: center;
    padding: 16px 0;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. INITIALIZE CHAT HISTORY
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ============================================================
# 4. SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("## 🏭 INDUSTRIAL AI")
    st.caption("SMART DOCUMENT ASSISTANT")

    st.divider()

    st.markdown("### ⚙️ SYSTEM INFORMATION")

    st.markdown("""
    **AI Language Model:** FLAN-T5 Base

    **Embedding Model:** MiniLM

    **Vector Database:** FAISS

    **Architecture:** Retrieval-Augmented Generation
    """)

    st.divider()

    st.markdown("### 📚 KNOWLEDGE DOCUMENTS")

    st.write("📄 Machine Maintenance")
    st.write("📄 Industrial Safety")

    st.divider()

    st.markdown("### 🚀 AVAILABLE FEATURES")

    st.write("🔍 Document Retrieval")
    st.write("🤖 AI Answer Generation")
    st.write("📚 Source Identification")
    st.write("🛡️ Out-of-Scope Question Rejection")

    st.divider()

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption("AI Industrial Chatbot")
    st.caption("Project Demonstration")


# ============================================================
# 5. MAIN DASHBOARD HEADER
# ============================================================

st.markdown(
    '<div class="main-title">'
    '🏭 AI-Powered Industrial Chatbot'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Intelligent question answering for industrial maintenance '
    'and workplace safety.'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="status-box">'
    '● SYSTEM ONLINE &nbsp; | &nbsp; DOCUMENT RETRIEVAL READY'
    '</div>',
    unsafe_allow_html=True
)

st.info(
    "Welcome! Ask questions about your industrial maintenance "
    "and safety documents. Always follow approved workplace "
    "safety procedures."
)


# ============================================================
# 6. DISPLAY CHAT HISTORY
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            sources = message.get("sources", [])

            if sources:

                st.caption(
                    "📚 Document Sources: "
                    + ", ".join(sources)
                )


# ============================================================
# 7. QUESTION INPUT
# ============================================================

prompt = st.chat_input(
    "Ask about motor overheating, maintenance or industrial safety..."
)


# ============================================================
# 8. GENERATE AI ANSWER
# ============================================================

if prompt:

    # Save and display user question

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response

    with st.chat_message("assistant"):

        answer = ""
        sources = []

        with st.spinner(
            "🔍 Searching documents and generating your answer..."
        ):

            try:

                answer, sources = generate_answer(prompt)

            except Exception as error:

                answer = (
                    "Sorry, an unexpected error occurred while "
                    "processing your question. Please try again."
                )

                st.error(f"Technical error: {error}")

        # Display answer

        st.markdown(answer)

        # Display source documents

        if sources:

            st.caption(
                "📚 Document Sources: "
                + ", ".join(sources)
            )

    # Save assistant response

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })


# ============================================================
# 9. FOOTER AND SAFETY DISCLAIMER
# ============================================================

st.divider()

st.markdown(
    '<div class="footer">'
    'Powered by Hugging Face | Sentence Transformers | FAISS | Streamlit'
    '<br><br>'
    'Educational demonstration only. Not a substitute for approved '
    'industrial operating or safety procedures.'
    '</div>',
    unsafe_allow_html=True
)
