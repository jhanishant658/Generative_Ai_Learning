from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
vectorstore = Chroma(
    collection_name="my_collection",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)
vectorstore.persist()

retriever =  vectorstore.as_retriever(
   search_type="mmr",
    search_kwargs={"k": 2, "fetch_k": 4, "lambda_mult": 0.85}
)
op = retriever.invoke("tell me who is best batsman")
print(op)