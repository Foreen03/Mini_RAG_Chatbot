from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda
from file_history_store import get_history
from vector_stores import VectorStoreService
from langchain.embeddings import init_embeddings
from langchain_openai import ChatOpenAI
import config_data as config

def print_prompt(prompt):
    print("=" * 20)
    print(prompt)
    print("=" * 20)
    return prompt

class RagService(object):
    def __init__(self):
        self.vector_service = VectorStoreService(
            embedding=init_embeddings(
                model=config.embedding_model_name,
                base_url=config.base_url,
                check_embedding_ctx_length = False,
            )
        )
        self.prompt_template = ChatPromptTemplate.from_messages(
            [
                ("system", "Answer the user's questions concisely and professionally "
                           "based on the provided reference materials. Reference materials: {context}."),
                ("system", "Here is the user's conversation history:"),
                MessagesPlaceholder("history"),
                ("human", "Please answer the user's question: {input}")
            ]
        )
        self.chat_model = ChatOpenAI(
            base_url=config.base_url,
            model=config.chat_model_name
        )
        self.chain = self.__get_chain()

    def __get_chain(self):

        retriever = self.vector_service.get_retriever()

        def format_document(docs: list[Document]):
            if not docs:
                return "No relevant reference materials"
            formatted_str = ""
            for doc in docs:
                formatted_str += f" Document fragment: {doc.page_content}\nDocument metadata: {doc.metadata}\n\n"
            return formatted_str

        def format_for_retriever(value: dict) -> str:
            return value["input"]

        def format_for_prompt_template(value):
            new_value = {}
            new_value["input"] = value["input"]["input"]
            new_value["context"] = value["context"]
            new_value["history"] = value["input"]["history"]
            return new_value

        chain = (
            {
                "input": RunnablePassthrough(),
                "context": RunnableLambda(format_for_retriever) | retriever | format_document
            } | RunnableLambda(format_for_prompt_template) | self.prompt_template | print_prompt | self.chat_model | StrOutputParser()
        )

        conversation_chain = RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key="input",
            history_messages_key="history"
        )

        return conversation_chain

if __name__ == "__main__":
    # session id config
    session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }
    res = RagService().chain.invoke({"input": "What color clothes should I wear in spring?"}, session_config)
    print(res)