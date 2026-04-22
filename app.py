import streamlit as st
from utils.git_loader import clone_repository
from utils.scanner import scan_code_files
from utils.reader import read_file_content

from agents.multi_agent import fast_review
from pr_agent.diff_checker import compare_code
from pr_agent.merge_reviewer import review_merge

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="AI Review",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------
# CLEAN CSS
# ---------------------------
st.markdown("""
<style>
section[data-testid="stSidebar"] {
    background-color: #111827;
}
h1,h2,h3 {
    color:#00c6ff;
}
.stButton>button {
    background: linear-gradient(90deg,#00c6ff,#0072ff);
    color:white;
    border:none;
    border-radius:10px;
    padding:10px 24px;
    font-weight:bold;
}
.stTextInput input, .stTextArea textarea {
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# SIDEBAR
# ---------------------------
st.sidebar.title("🤖 AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Dashboard",
        "📂 Codebase Review",
        "🔀 PR Review",
        "ℹ️ About"
    ]
)

# ---------------------------
# DASHBOARD
# ---------------------------
if page == "🏠 Dashboard":

    st.title("🤖 Agentic AI Code Review System")

    c1, c2, c3 = st.columns(3)

    c1.metric("Modes", "2")
    c2.metric("Speed", "Optimized")
    c3.metric("LLM", "Llama 3.2")

    st.info("Use sidebar to access Codebase Review or PR Review.")

# ---------------------------
# CODEBASE REVIEW
# ---------------------------
elif page == "📂 Codebase Review":

    st.title("📂 Repository Review")

    repo_url = st.text_input(
        "Enter GitHub Repository URL",
        placeholder="https://github.com/user/repo.git"
    )

    if st.button("🚀 Analyze Repository"):

        if repo_url.strip() == "":
            st.warning("Please enter repository URL")

        else:
            try:
                repo_name, save_path = clone_repository(repo_url)

                st.success(f"Loaded: {repo_name}")

                files = scan_code_files(save_path)

                st.metric("Files Found", len(files))

                if len(files) == 0:
                    st.warning("No valid code files found.")
                else:
                    file = files[0]

                    st.write("### Reviewing File")
                    st.code(file)

                    code = read_file_content(file)

                    with st.spinner("Running Fast AI Review..."):
                        result = fast_review(code)

                    st.subheader("🤖 AI Review Report")
                    st.write(result)

            except Exception as e:
                st.error(str(e))

# ---------------------------
# PR REVIEW
# ---------------------------
elif page == "🔀 PR Review":

    st.title("🔀 Pull Request Review")

    old_code = st.text_area("Old Code", height=220)
    new_code = st.text_area("New Code", height=220)

    if st.button("🔍 Review Pull Request"):

        if old_code.strip() == "" or new_code.strip() == "":
            st.warning("Please enter both old and new code.")
        else:
            diff = compare_code(old_code, new_code)

            st.subheader("📌 Code Changes")
            st.code(diff)

            with st.spinner("Fast PR Review Running..."):
                result = review_merge(diff)

            st.subheader("🤖 AI Decision")
            st.write(result)

# ---------------------------
# ABOUT
# ---------------------------
else:

    st.title("ℹ️ About")

    st.write("""
This project is an Agentic AI system built using:

- Python
- Streamlit
- LangChain
- GitPython
- Ollama

Features:

- Fast Repository Review
- Fast Pull Request Review
- AI Decision Engine
- Optimized Performance
""")