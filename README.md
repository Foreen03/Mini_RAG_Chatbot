# RAG Chatbot

An open-source Retrieval-Augmented Generation (RAG) chatbot using LangChain and Streamlit. This project provides an intelligent customer service interface that can answer questions based on your own knowledge base.

## Features

* **Knowledge Base Update Service**: Easily upload text documents to update the local vector database.
* **Intelligent Customer Service**: A sleek Streamlit chat interface for interacting with your RAG model.
* **Configurable Setup**: Adjust model endpoints, collection names, and splitting strategies in `config_data.py`.

## Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
Set up your API credentials. The project uses standard environment variables.
```bash
# Example for Windows (Command Prompt)
set OPENAI_API_KEY=your_api_key

# Example for Linux / macOS
export OPENAI_API_KEY="your_api_key"
```
Feel free to modify `config_data.py` to point to a different base URL or model (e.g., using Alibaba Cloud or OpenAI models).

### 3. Upload Knowledge Base
Run the file uploader app to populate your vector store (`chroma_db`):
```bash
streamlit run app_file_uploader.py
```
Upload your `.txt` files through the browser interface.

### 4. Start Chatting
Run the main Q&A app to start chatting:
```bash
streamlit run app_qa.py
```

## Structure
* `config_data.py`: Centralized configuration file.
* `knowledge_base.py` & `app_file_uploader.py`: Handles vector storage logic and Streamlit UI for file uploads.
* `rag.py` & `app_qa.py`: Handles RAG pipeline and Streamlit UI for the chatbot.
* `vector_stores.py`: Chroma DB connection singleton.
* `file_history_store.py`: Session history manager.

## License
MIT License. See the `LICENSE` file for more details.
