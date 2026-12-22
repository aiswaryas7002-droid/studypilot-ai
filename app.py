
import streamlit as st
from pdf_processor import extract_text
from llm import ask_gemini

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="StudyPilot AI | Smart Learning",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- PROFESSIONAL CSS ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #f6f8fc;
    color: #172544;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #101b35;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* Main headings */

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #172544;
}

.subtitle {
    color: #64748b;
    font-size: 15px;
}

/* Hero section */

.hero {
    background: linear-gradient(120deg, #172b55, #3159a5);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-size: 30px;
}

.hero p {
    color: #dce6ff !important;
}

/* Dashboard cards */

.metric-card {
    background: white;
    border: 1px solid #e7ebf3;
    padding: 22px;
    border-radius: 14px;
    min-height: 125px;
}

.metric-title {
    color: #77839b;
    font-size: 13px;
}

.metric-value {
    font-size: 25px;
    font-weight: 800;
    color: #172544;
}

.feature-card {
    background: white;
    border: 1px solid #e7ebf3;
    padding: 22px;
    border-radius: 14px;
    min-height: 155px;
    color: #172544;
}

.feature-card h3 {
    color: #172544;
}

.feature-card p {
    color: #64748b;
}

/* General text */

.stApp .stMarkdown p,
.stApp .stMarkdown li,
.stApp .stMarkdown h1,
.stApp .stMarkdown h2,
.stApp .stMarkdown h3 {
    color: #172544;
}

/* AI chat messages */

[data-testid="stChatMessage"] {
    background-color: #ffffff !important;
    border: 1px solid #e5eaf2;
    border-radius: 12px;
    padding: 15px;
}

/* AI response text */

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] h1,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] h2,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] h3 {
    color: #172544 !important;
}

/* Chat input */

[data-testid="stChatInput"] {
    background-color: #ffffff !important;
    border: 1px solid #dce3ef !important;
    border-radius: 12px;
}

[data-testid="stChatInput"] textarea {
    color: #172544 !important;
    background-color: #ffffff !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #8490a5 !important;
}

/* Other inputs */

.stTextInput input,
.stTextArea textarea {
    color: #172544 !important;
    background-color: #ffffff !important;
}

/* Buttons */

div.stButton > button {
    background: #3159a5;
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: 600;
}

div.stButton > button:hover {
    background: #203f7d;
    color: white !important;
}

/* File uploader */

[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #9aaccb;
    border-radius: 12px;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""

if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ---------------- SIDEBAR ----------------

st.sidebar.markdown("# 📚 StudyPilot AI")
st.sidebar.caption("YOUR PERSONAL AI LEARNING PLATFORM")

st.sidebar.divider()

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Dashboard",
        "My Documents",
        "AI Tutor",
        "Smart Summary",
        "Exam Studio"
    ]
)

st.sidebar.divider()

st.sidebar.caption("POWERED BY GEMINI AI")
st.sidebar.caption("Version 1.0")


# ---------------- HELPER ----------------

def generate_ai(prompt):
    return ask_gemini(prompt)


# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to StudyPilot AI 👋</h1>
        <p>Your intelligent learning companion.
        Upload your notes, understand concepts and prepare for exams.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">DOCUMENT STATUS</div>
            <div class="metric-value">
                {"Ready" if st.session_state.pdf_text else "No PDF"}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">EXTRACTED CHARACTERS</div>
            <div class="metric-value">
                {len(st.session_state.pdf_text):,}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">AI QUESTIONS ASKED</div>
            <div class="metric-value">
                {sum(1 for item in st.session_state.chat_history if item["role"] == "user")}
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.subheader("Your Learning Workspace")
    st.caption("Choose a tool to continue your learning.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>📄 My Documents</h3>
            <p>Upload and extract text from your PDF study materials.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.markdown("""
        <div class="feature-card">
            <h3>📝 Smart Summary</h3>
            <p>Convert lengthy study materials into simple notes.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>🤖 AI Tutor</h3>
            <p>Ask questions and understand difficult concepts.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.markdown("""
        <div class="feature-card">
            <h3>🎯 Exam Studio</h3>
            <p>Generate important questions and practice quizzes.</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- DOCUMENTS ----------------

elif page == "My Documents":

    st.markdown(
        '<div class="main-title">My Documents</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Upload your study materials and let AI process them.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    pdf = st.file_uploader(
        "Upload your PDF document",
        type=["pdf"]
    )

    if pdf:

        st.info(f"Selected document: {pdf.name}")

        if st.button("Process Document", use_container_width=True):

            try:
                with st.spinner("Extracting PDF content. Please wait..."):

                    text = extract_text(pdf)

                    st.session_state.pdf_text = text
                    st.session_state.pdf_name = pdf.name
                    st.session_state.chat_history = []

                st.success("Document processed successfully!")

            except Exception as e:
                st.error(f"Processing failed: {e}")

    if st.session_state.pdf_text:

        st.divider()
        st.subheader("Document Information")

        st.write("File:", st.session_state.pdf_name)
        st.write(
            "Extracted characters:",
            f"{len(st.session_state.pdf_text):,}"
        )

        with st.expander("Preview extracted content"):
            st.text_area(
                "Document text",
                st.session_state.pdf_text,
                height=350
            )


# ---------------- AI TUTOR ----------------

elif page == "AI Tutor":

    st.markdown(
        '<div class="main-title">AI Tutor</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Your personal AI assistant for understanding study materials.</p>',
        unsafe_allow_html=True
    )

    if not st.session_state.pdf_text:

        st.warning("Please upload a PDF in My Documents first.")

    else:

        st.success(f"Learning from: {st.session_state.pdf_name}")

        for item in st.session_state.chat_history:

            with st.chat_message(item["role"]):
                st.markdown(item["content"])

        question = st.chat_input("Ask something about your PDF...")

        if question:

            st.session_state.chat_history.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            prompt = f"""
You are StudyPilot AI, a helpful study tutor.

Answer using the provided study material.
Explain in simple English and use examples where helpful.
Do not invent facts outside the document.

DOCUMENT:
{st.session_state.pdf_text}

QUESTION:
{question}
"""

            with st.chat_message("assistant"):

                try:
                    with st.spinner("Preparing your answer..."):
                        answer = generate_ai(prompt)

                    st.markdown(answer)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"AI service error: {e}")


# ---------------- SMART SUMMARY ----------------

elif page == "Smart Summary":

    st.markdown(
        '<div class="main-title">Smart Summary</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Understand more in less time.</p>',
        unsafe_allow_html=True
    )

    if not st.session_state.pdf_text:

        st.warning("Please upload a PDF first.")

    else:

        summary_type = st.selectbox(
            "Choose summary format",
            [
                "Simple Summary",
                "Important Points",
                "Exam Notes",
                "Detailed Summary"
            ]
        )

        if st.button("Generate Summary", use_container_width=True):

            prompt = f"""
Create a {summary_type} of the following study document.

Use simple English, clear headings and important points.
Preserve important definitions and concepts.
Do not invent information.

DOCUMENT:
{st.session_state.pdf_text}
"""

            try:
                with st.spinner("Creating your summary..."):
                    result = generate_ai(prompt)

                st.subheader("Your Study Summary")
                st.markdown(result)

            except Exception as e:
                st.error(f"AI service error: {e}")


# ---------------- EXAM STUDIO ----------------

elif page == "Exam Studio":

    st.markdown(
        '<div class="main-title">Exam Studio</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Prepare smarter with AI-generated study material.</p>',
        unsafe_allow_html=True
    )

    if not st.session_state.pdf_text:

        st.warning("Please upload a PDF first.")

    else:

        exam_type = st.selectbox(
            "Select your study material",
            [
                "Important Questions and Answers",
                "Short Answer Questions",
                "Multiple Choice Questions",
                "Long Answer Questions",
                "Important Definitions"
            ]
        )

        difficulty = st.selectbox(
            "Difficulty level",
            ["Easy", "Medium", "Advanced"]
        )

        if st.button("Generate Study Material", use_container_width=True):

            prompt = f"""
You are an exam preparation assistant.

Create {exam_type} at {difficulty} difficulty level
based on the following document.

Use simple English.
Focus on important concepts.
For MCQs, include four options and identify the correct answer.
Do not invent information outside the document.

DOCUMENT:
{st.session_state.pdf_text}
"""

            try:
                with st.spinner("Preparing exam material..."):
                    result = generate_ai(prompt)

                st.subheader("Your Exam Material")
                st.markdown(result)

            except Exception as e:
                st.error(f"AI service error: {e}")
