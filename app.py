import streamlit as st
from agent import run_agent

st.set_page_config(
    page_title="AI Testing Agent",
    page_icon="🤖",
    layout="wide"
)

# Header
st.title("🤖 AI Smart Testing Agent")
st.markdown("### Fully Automated Agentic Testing System")
st.markdown("---")

# Input Section
st.subheader("🔧 Enter Testing Details")

col1, col2 = st.columns(2)

with col1:
    url = st.text_input("🌐 Project URL", "https://google.com")
    module = st.text_input("📌 Module Name", "Homepage")

with col2:
    scope = st.selectbox(
        "🧪 Testing Scope",
        ["Functional Testing", "UI Testing", "Regression Testing"]
    )

    browser = st.selectbox(
        "🌍 Browser",
        ["Chrome", "Firefox", "Edge"]
    )

# Run Button
if st.button("🚀 Run Agent", use_container_width=True):

    with st.spinner("Running intelligent tests..."):
        result = run_agent(url, module, scope, browser)

    st.success("✅ Execution Completed Successfully")

    tab1, tab2, tab3 = st.tabs(
        ["🛠 Workflow", "📊 Result", "📄 Report"]
    )

    # Workflow
    with tab1:
        st.subheader("Generated Workflow")
        st.write(result["workflow"])

    # Results
    with tab2:
        st.subheader("Execution Results")

        st.success(result["status"])

        colA, colB = st.columns(2)

        with colA:
            st.metric("Links", result["links"])
            st.metric("Buttons", result["buttons"])

        with colB:
            st.metric("Inputs", result["inputs"])
            st.metric("Page Title", result["title"])

        if result["screenshot"]:
            st.image(result["screenshot"], caption="Captured Screenshot")

    # Report
    with tab3:
        st.subheader("Generated Report")
        st.code(result["report"])

        st.download_button(
            "📥 Download Report",
            result["report"],
            file_name="testing_report.txt"
        )