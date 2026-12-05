
import streamlit as st
from io import BytesIO

from modules.resume_analyzer import extract_resume_text, analyze_resume
from modules.jd_analyzer import analyze_job_description, match_resume_with_jd
from modules.question_generator import generate_interview_questions
from modules.interview import conduct_interview
from modules.evaluator import generate_performance_report

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="HirePrep AI | Interview Intelligence",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "resume_text": "",
    "resume_name": "",
    "jd_text": "",
    "results": {},
    "interview_count": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #090b0a;
    --panel: #111512;
    --panel2: #171c18;
    --border: #28332b;
    --green: #c5f36b;
    --muted: #929b91;
    --white: #f3f5ef;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: var(--bg);
    color: var(--white);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #0e120f;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: var(--muted);
}

[data-testid="stSidebar"] .stRadio label {
    padding: 8px 5px;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--white);
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(38px, 5vw, 65px);
    line-height: 1.08;
    font-weight: 700;
    letter-spacing: -3px;
    color: #f3f5ef;
}

.hero-highlight {
    color: var(--green);
}

.eyebrow {
    color: var(--green);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero-description {
    color: #a3aca2;
    font-size: 15px;
    line-height: 1.8;
    max-width: 650px;
    margin-top: 18px;
}

.section-label {
    color: var(--green);
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
    text-transform: uppercase;
}

.panel {
    background: linear-gradient(145deg, #151b16, #101411);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 23px;
    margin-bottom: 15px;
}

.feature-card {
    background: #111713;
    border: 1px solid #27332a;
    border-radius: 14px;
    padding: 21px;
    min-height: 175px;
    transition: all 0.25s ease;
}

.feature-card:hover {
    border-color: var(--green);
    transform: translateY(-3px);
    background: #171f18;
}

.feature-number {
    color: var(--green);
    font-family: 'Space Grotesk', sans-serif;
    font-size: 12px;
    letter-spacing: 1px;
}

.feature-icon {
    font-size: 25px;
    margin: 17px 0 10px 0;
}

.feature-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 17px;
    font-weight: 600;
    color: #f3f5ef;
}

.feature-desc {
    color: #929b91;
    font-size: 12px;
    line-height: 1.7;
    margin-top: 7px;
}

.stat-card {
    background: #111713;
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 17px;
}

.stat-label {
    color: #929b91;
    font-size: 11px;
    letter-spacing: 1px;
    text-transform: uppercase;
}

.stat-value {
    font-family: 'Space Grotesk', sans-serif;
    color: var(--green);
    font-size: 27px;
    font-weight: 700;
    margin-top: 7px;
}

.result-panel {
    background: #121813;
    border: 1px solid #344538;
    border-radius: 14px;
    padding: 24px;
}

div.stButton > button {
    background: var(--green);
    color: #10150f;
    border: 1px solid var(--green);
    border-radius: 8px;
    min-height: 43px;
    font-weight: 700;
    transition: 0.2s ease;
}

div.stButton > button:hover {
    background: #d9ff91;
    border-color: #d9ff91;
    color: #10150f;
    transform: translateY(-1px);
}

.stTextArea textarea, .stTextInput input {
    background: #111713 !important;
    color: #f3f5ef !important;
    border: 1px solid #344238 !important;
    border-radius: 9px !important;
}

.stTextArea textarea:focus, .stTextInput input:focus {
    border-color: var(--green) !important;
    box-shadow: 0 0 0 1px var(--green) !important;
}

[data-testid="stFileUploader"] {
    background: #111713;
    border: 1px dashed #52634f;
    border-radius: 12px;
    padding: 12px;
}

[data-testid="stFileUploader"] section {
    background: transparent;
}

.stAlert {
    border-radius: 10px;
}

hr {
    border-color: #263129;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def save_result(key, result):
    st.session_state.results[key] = result

def show_result(key, heading):

    result = st.session_state.results.get(key)

    if result:
        st.markdown("---")
        st.markdown(f"### {heading}")

        with st.container(border=True):
            st.markdown(result)

def check_resume():

    if not st.session_state.resume_text.strip():
        st.warning("Please upload your resume from the sidebar first.")
        return False

    return True

def check_jd():

    if not st.session_state.jd_text.strip():
        st.warning("Please enter a job description.")
        return False

    return True

def page_heading(label, heading, description):

    st.markdown(f'<div class="eyebrow">{label}</div>', unsafe_allow_html=True)
    st.markdown(f"## {heading}")
    st.markdown(
        f'<div style="color:#929b91; margin-bottom:25px;">{description}</div>',
        unsafe_allow_html=True
    )

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="font-family:Space Grotesk; font-size:25px; font-weight:700;">
        HIREPREP<span style="color:#c5f36b;">.</span>
    </div>
    <div style="font-size:10px; letter-spacing:2px; color:#929b91;">
        INTERVIEW INTELLIGENCE
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown('<div class="section-label">WORKSPACE</div>',
                unsafe_allow_html=True)

    menu = st.radio(
        "Navigation",
        [
            "Overview",
            "Resume Intelligence",
            "Job Analyzer",
            "Job Fit Analysis",
            "Question Studio",
            "Interview Room",
            "Performance Lab"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown('<div class="section-label">YOUR PROFILE</div>',
                unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        help="Upload a text-based PDF resume."
    )

    if uploaded_file is not None:

        if uploaded_file.name != st.session_state.resume_name:

            try:
                with st.spinner("Reading your resume..."):

                    pdf_data = BytesIO(uploaded_file.getvalue())
                    extracted = extract_resume_text(pdf_data)

                    st.session_state.resume_text = extracted
                    st.session_state.resume_name = uploaded_file.name

                if extracted.strip():
                    st.success("Resume successfully loaded.")
                else:
                    st.warning("No readable text found in this PDF.")

            except Exception as error:
                st.error("Could not read this PDF.")
                st.caption(str(error))

    if st.session_state.resume_text:
        st.markdown(
            f"""
            <div class="panel" style="padding:12px;">
                <div style="color:#c5f36b;font-size:12px;">● RESUME READY</div>
                <div style="font-size:12px;color:#929b91;margin-top:5px;">
                    {st.session_state.resume_name}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    st.markdown(
        '<div style="color:#788378;font-size:11px;">POWERED BY GROQ AI<br>HIREPREP AI · 2026</div>',
        unsafe_allow_html=True
    )

# =====================================================
# OVERVIEW / DASHBOARD
# =====================================================

if menu == "Overview":

    st.markdown('<div class="eyebrow">YOUR PERSONAL AI WORKSPACE</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="hero-title">
        Your next opportunity<br>
        starts <span class="hero-highlight">here.</span>
    </div>
    <div class="hero-description">
        Understand your strengths. Discover your skill gaps.
        Practice with AI. Walk into your next interview with confidence.
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">PROFILE STATUS</div>
            <div class="stat-value" style="font-size:19px;">
                {"READY" if st.session_state.resume_text else "PENDING"}
            </div>
            <div style="color:#929b91;font-size:11px;">Resume workspace</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stat-card">
            <div class="stat-label">AI ENGINE</div>
            <div class="stat-value" style="font-size:19px;">ACTIVE</div>
            <div style="color:#929b91;font-size:11px;">Groq LLM integration</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-label">ANSWERS EVALUATED</div>
            <div class="stat-value">{st.session_state.interview_count}</div>
            <div style="color:#929b91;font-size:11px;">Current session</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown("### Explore your workspace")
    st.caption("Everything you need to prepare for your next interview.")

    features = [
        ("01", "📄", "Resume Intelligence",
         "Extract your skills, education, projects and professional strengths."),
        ("02", "💼", "Job Analyzer",
         "Understand job requirements, qualifications and responsibilities."),
        ("03", "🎯", "Job Fit Analysis",
         "Compare your resume against a target role and discover skill gaps."),
        ("04", "🧠", "Question Studio",
         "Generate personalized technical, HR and project-based questions."),
        ("05", "🎤", "Interview Room",
         "Practice answers and receive intelligent feedback from AI."),
        ("06", "📊", "Performance Lab",
         "Review your performance and create an actionable improvement plan.")
    ]

    for row in range(2):

        cols = st.columns(3)

        for i, col in enumerate(cols):

            number, icon, title, description = features[row * 3 + i]

            with col:
                st.markdown(f"""
                <div class="feature-card">
                    <div class="feature-number">MODULE {number}</div>
                    <div class="feature-icon">{icon}</div>
                    <div class="feature-name">{title}</div>
                    <div class="feature-desc">{description}</div>
                </div>
                """, unsafe_allow_html=True)

    st.write("")
    st.info("Start by uploading your resume from the left sidebar.")

# =====================================================
# RESUME INTELLIGENCE
# =====================================================

elif menu == "Resume Intelligence":

    page_heading(
        "MODULE 01 / PROFILE INTELLIGENCE",
        "Know your professional DNA.",
        "Turn your resume into structured insights using AI."
    )

    if st.session_state.resume_text:

        st.markdown(
            f"**Uploaded document:** `{st.session_state.resume_name}`"
        )

        if st.button("Analyze My Resume", use_container_width=True):

            with st.spinner("AI is studying your professional profile..."):

                result = analyze_resume(st.session_state.resume_text)
                save_result("resume", result)

        show_result("resume", "Your Resume Intelligence Report")

    else:
        st.warning("Upload your PDF resume from the sidebar to continue.")

# =====================================================
# JOB ANALYZER
# =====================================================

elif menu == "Job Analyzer":

    page_heading(
        "MODULE 02 / ROLE INTELLIGENCE",
        "Understand the opportunity.",
        "Decode job descriptions into skills, responsibilities and requirements."
    )

    jd = st.text_area(
        "JOB DESCRIPTION",
        value=st.session_state.jd_text,
        height=220,
        placeholder="Paste the complete job description here..."
    )

    if jd != st.session_state.jd_text:
        st.session_state.jd_text = jd

    if st.button("Analyze Job Description", use_container_width=True):

        if check_jd():

            with st.spinner("Analyzing job requirements..."):

                result = analyze_job_description(st.session_state.jd_text)
                save_result("jd", result)

    show_result("jd", "Job Intelligence Report")

# =====================================================
# JOB FIT ANALYSIS
# =====================================================

elif menu == "Job Fit Analysis":

    page_heading(
        "MODULE 03 / COMPATIBILITY ENGINE",
        "Are you the right fit?",
        "Discover how your profile aligns with your target job."
    )

    jd = st.text_area(
        "TARGET JOB DESCRIPTION",
        value=st.session_state.jd_text,
        height=220,
        placeholder="Paste the job requirements..."
    )

    if jd != st.session_state.jd_text:
        st.session_state.jd_text = jd

    if st.button("Calculate Job Compatibility", use_container_width=True):

        if check_resume() and check_jd():

            with st.spinner("Comparing your resume with job requirements..."):

                result = match_resume_with_jd(
                    st.session_state.resume_text,
                    st.session_state.jd_text
                )

                save_result("matching", result)

    show_result("matching", "Your Job Fit Analysis")

# =====================================================
# QUESTION STUDIO
# =====================================================

elif menu == "Question Studio":

    page_heading(
        "MODULE 04 / QUESTION INTELLIGENCE",
        "Prepare for every question.",
        "Generate interview questions tailored to your resume and target role."
    )

    jd = st.text_area(
        "TARGET ROLE / JOB DESCRIPTION",
        value=st.session_state.jd_text,
        height=200,
        placeholder="Paste the job description..."
    )

    if jd != st.session_state.jd_text:
        st.session_state.jd_text = jd

    if st.button("Generate My Questions", use_container_width=True):

        if check_resume() and check_jd():

            with st.spinner("Building your personalized interview set..."):

                result = generate_interview_questions(
                    st.session_state.resume_text,
                    st.session_state.jd_text
                )

                save_result("questions", result)

    show_result("questions", "Your Personalized Interview Set")

# =====================================================
# INTERVIEW ROOM
# =====================================================

elif menu == "Interview Room":

    page_heading(
        "MODULE 05 / LIVE PRACTICE",
        "Welcome to the Interview Room.",
        "Answer a question. Get honest feedback. Improve with every attempt."
    )

    st.markdown("""
    <div class="panel">
        <div class="section-label">YOUR PRACTICE SESSION</div>
        <div style="font-family:Space Grotesk;font-size:21px;font-weight:600;margin-top:10px;">
            Think clearly. Answer confidently.
        </div>
        <div style="color:#929b91;font-size:13px;margin-top:8px;">
            Enter a question and your response to receive an AI evaluation.
        </div>
    </div>
    """, unsafe_allow_html=True)

    question = st.text_input(
        "INTERVIEW QUESTION",
        placeholder="Example: Explain the difference between a list and a tuple in Python."
    )

    answer = st.text_area(
        "YOUR RESPONSE",
        height=220,
        placeholder="Write your answer as if you are speaking to an interviewer..."
    )

    if st.button("Evaluate My Answer", use_container_width=True):

        if question.strip() and answer.strip():

            with st.spinner("Your interviewer is evaluating your answer..."):

                result = conduct_interview(question, answer)

                save_result("interview", result)
                st.session_state.interview_count += 1

        else:
            st.warning("Please enter both the question and your answer.")

    show_result("interview", "Your Interview Feedback")

# =====================================================
# PERFORMANCE LAB
# =====================================================

elif menu == "Performance Lab":

    page_heading(
        "MODULE 06 / PERFORMANCE INTELLIGENCE",
        "Measure. Learn. Improve.",
        "Generate a detailed report from your interview answers and feedback."
    )

    history = st.text_area(
        "INTERVIEW HISTORY",
        height=260,
        placeholder="""Paste your interview questions, answers, scores and feedback here...

Example:
Question: What is Python?
Answer: Python is a high-level programming language.
Score: 8/10
Feedback: Good explanation, but add examples."""
    )

    if st.button("Generate Performance Report", use_container_width=True):

        if history.strip():

            with st.spinner("Generating your performance insights..."):

                result = generate_performance_report(history)
                save_result("report", result)

        else:
            st.warning("Please enter your interview history.")

    show_result("report", "Your Performance Report")

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown("""
<div style="text-align:center; padding:15px 0 5px 0;">
    <div style="font-family:Space Grotesk;font-size:17px;font-weight:700;">
        HIREPREP<span style="color:#c5f36b;">.</span>
    </div>
    <div style="font-size:11px;color:#788378;letter-spacing:1px;margin-top:5px;">
        INTELLIGENCE FOR YOUR NEXT OPPORTUNITY
    </div>
</div>
""", unsafe_allow_html=True)