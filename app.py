import streamlit as st
import os

# Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton > button {
        width: 100%;
        margin-top: 1rem;
        background-color: #4CAF50;
        color: white;
        font-size: 1.1rem;
        padding: 0.5rem 1rem;
    }
    .stButton > button:hover {
        background-color: #45a049;
    }
    .title {
        font-size: 2.5rem;
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .result-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 4px solid #4CAF50;
    }
    </style>
""", unsafe_allow_html=True)

# App title
st.markdown('<p class="title">AI Resume Analyzer</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Upload your PDF resume and paste a job description to get a match analysis</p>', unsafe_allow_html=True)

# Initialize session state
if 'analysis_done' not in st.session_state:
    st.session_state.analysis_done = False
    st.session_state.results = None

# Create two columns for input
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📄 Resume Upload")
    uploaded_file = st.file_uploader("Choose a PDF resume", type=["pdf"], help="Upload a PDF file containing your resume")

with col2:
    st.markdown("### 📝 Job Description")
    job_description = st.text_area("Paste the job description here", height=300, placeholder="Paste the job description you want to analyze against...")

# Analyze button
analyze_col1, analyze_col2, analyze_col3 = st.columns([1, 1, 1])
with analyze_col1:
    analyze_button = st.button("🔍 Analyze Resume", use_container_width=True)

# Handle analysis
if analyze_button:
    if uploaded_file is None:
        st.error("⚠️ Please upload a resume PDF first!")
    elif not job_description.strip():
        st.error("⚠️ Please paste a job description!")
    else:
        st.session_state.analysis_done = True
        st.session_state.results = {
            'resume_file': uploaded_file.name,
            'job_description': job_description,
            'resume_text': None  # Will be populated after parsing
        }
        st.success("✅ Resume uploaded successfully! Click Analyze again to start analysis.")

# Display results if analysis is done
if st.session_state.analysis_done and st.session_state.results:
    st.markdown("---")
    st.markdown("### 📊 Analysis Results")
    
    # Placeholder for results - will be updated after parsing
    st.info("Run the analysis to see results here")

st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.8rem;">
        Built with ❤️ by a BCA student | AI Resume Analyzer v1.0
    </div>
""", unsafe_allow_html=True)