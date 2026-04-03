import streamlit as st
from pathlib import Path
from app.core.paths import PAPERS_DIR
from app.services.chat_service import chat_with_knowledge

st.set_page_config(page_title="EcoPOEM AI", layout="wide")
st.title("EcoPOEM AI Research Copilot")

model_name = st.sidebar.selectbox(
    "Choose model",
    ["gpt-4.1-mini", "gpt-4.1", "deepseek-chat"]
)

uploaded_file = st.sidebar.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file is not None:
    save_path = PAPERS_DIR / uploaded_file.name
    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.sidebar.success(f"Saved: {uploaded_file.name}")

question = st.text_area("Ask a question about your papers")

if st.button("Run") and question.strip():
    with st.spinner("Thinking..."):
        try:
            answer = chat_with_knowledge(question, model_name=model_name)
            st.markdown("### Answer")
            st.write(answer)
        except Exception as e:
            st.error(str(e))