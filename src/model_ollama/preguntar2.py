from creacion import collection2
from embedding_ollama.embedding_model import embeddings

# results = collection2.query(
#     query_texts=["quien fue martin lutero?"],
#     n_results=2
# )


# print(results)


# Create a vector store with a sample text
from langchain_core.vectorstores import InMemoryVectorStore

text = "LangChain is the framework for building context-aware reasoning applications"
from historias import reforma_info, evangelizacion_info, brujas_info
text_full = reforma_info + evangelizacion_info + brujas_info
vectorstore = InMemoryVectorStore.from_texts(
    [text_full],


    embedding=embeddings,
)

# Use the vectorstore as a retriever
retriever = vectorstore.as_retriever()

# Retrieve the most similar text
retrieved_documents = retriever.invoke("que fue la caza de brujas?")

# Show the retrieved document's content
print(retrieved_documents[0].page_content)