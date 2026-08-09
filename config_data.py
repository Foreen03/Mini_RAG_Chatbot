md5_path = "./md5.text"

# Chroma
collection_name = "rag"
persist_directory = "./chroma_db"

# spliter
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n", ".", "!", "?", " ", ""]
max_split_char_number = 1000

#
similarity_threshold = 1


embedding_model_name = "openai:text-embedding-v4"
chat_model_name = "qwen3-max"
base_url = "https://ws-gpokpm24o9p8zb76.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1"

session_config = {
    "configurable": {
        "session_id": "user_001"
    }
}