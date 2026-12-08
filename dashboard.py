import streamlit as st
import requests
import os
 
st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🔬",
    layout="wide"
)
 
st.title("🔬 Multi-Agent Research System")
st.caption("AI-powered collaborative research and report generation")
 
st.markdown("---")
 
query = st.text_area(
    "Enter your research question",
    placeholder="Example: Analyse the latest Agentic AI trends, applications and limitations.",
    height=120
)
 
if st.button("🚀 Start AI Research", type="primary"):
    if len(query.strip()) < 10:
        st.error("Please enter at least 10 characters.")
    else:
        with st.spinner("AI agents are collaborating..."):
            try:
                response = requests.post(
                    f"{os.getenv('API_BASE_URL', 'http://localhost:8000').rstrip('/')}/research",
                    json={"query": query},
                    timeout=300
                )
                response.raise_for_status()
                data = response.json()
 
                st.success("Research completed!")
 
                st.subheader("📋 Research Plan")
                for task in data["plan"]:
                    st.write("•", task)
 
                st.subheader("🌐 Research Sources")
                for source in data["sources"]:
                    st.markdown(
                        f"**[{source['title']}]({source['url']})**"
                    )
                    st.write(source["snippet"])
 
                st.subheader("🧠 Analysis")
                st.write(data["analysis"])
 
                st.subheader("🔍 Critic Review")
                st.write(data["review"])
 
                st.subheader("📑 Final Research Report")
                st.markdown(data["final_report"])
 
                st.download_button(
                    "Download Research Report",
                    data=data["final_report"],
                    file_name="research_report.md",
                    mime="text/markdown"
                )
 
            except requests.RequestException as exc:
                st.error(f"Research API error: {exc}")
 
st.markdown("---")
st.caption("Built with Python | FastAPI | Groq | Multi-Agent Architecture")
