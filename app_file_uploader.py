import streamlit as st
from knowledge_base import KnowledgeBaseService
import time

st.title("Knowledge Base Update Service")

uploader_file = st.file_uploader(
    label="Please upload a TXT file",
    type=["txt"],
    accept_multiple_files=False,
)

if "service" not in st.session_state:
    st.session_state["service"] = KnowledgeBaseService()

if uploader_file is not None:
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size / 1024 # kb

    st.subheader(f"Filename: {file_name}")
    st.write(f"Format: {file_type} | Size: {file_size:.2f} KB")

    # get_value
    text = uploader_file.getvalue().decode("utf-8")

    with st.spinner("Loading into knowledge base..."):
        time.sleep(1)
        result = st.session_state["service"].upload_by_str(text, file_name)
        st.write(result)

