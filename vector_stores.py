from langchain_chroma import Chroma
import config_data as config

class VectorStoreService(object):
    def __init__(self, embedding):
        self.embedding = embedding
        self.vector_store = Chroma(
            collection_name=config.collection_name,
            embedding_function=self.embedding,
            persist_directory=config.persist_directory,
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={"k": config.similarity_threshold})


if __name__ == "__main__":
    from langchain.embeddings import init_embeddings

    retriever = VectorStoreService(init_embeddings(
        model="openai:text-embedding-v4",
        base_url=config.base_url,
        check_embedding_ctx_length = False,
    )).get_retriever()

    res = retriever.invoke("My weight is 90kg, size recommendation")
    print(res)