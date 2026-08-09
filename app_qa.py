from time import sleep
from rag import RagService
import streamlit as st
import config_data as config

st.title("Intelligent Customer Service")
st.divider()

if "rag" not in st.session_state:
    st.session_state["rag"] = RagService()

if "message" not in st.session_state:
    st.session_state["message"] = [{"role": "assistant", "content": "Hello, how can I help you?"}]

for message in st.session_state["message"]:
    st.chat_message(message["role"]).write(message["content"])

prompt = st.chat_input()

if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["message"].append({"role": "user", "content": prompt})

    ai_res_list = []

    with st.spinner("AI is thinking"):
        res_stream = st.session_state["rag"].chain.stream({"input": prompt}, config.session_config)
        content = st.chat_message("assistant").write_stream(res_stream)
        st.session_state["message"].append({"role": "assistant", "content": content})
