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
def insertDataIntoVectorDB():
    doc1 = Document(page_content="Virat Kohli is the Indian Cricketer and he is currently best batsman in the world",
                    metadata={"source": "cricketer1.txt"})
    doc2 = Document(page_content="Dhoni is the former Indian Cricketer and he is best wicket keeper in the world",
                    metadata={"source": "cricketer2.txt"})
    doc3 = Document(page_content="Sachin Tendulkar is the former Indian Cricketer and he is also known as God of Cricket",
                    metadata={"source": "cricketer3.txt"})
    doc4 = Document(page_content="Jaspreet Bumrah is the Indian Cricketer and he is best fast bowler in the world",
                    metadata={"source": "cricketer4.txt"})
    docs = [doc1, doc2, doc3, doc4]
    ans = vectorstore.add_documents(docs)
    print("Data inserted into the vector database successfully.")
    print(ans)
def getDataFromVectorDB(text):
    op = vectorstore.similarity_search(text, k=2)
    print(op)
def updateData(id , docs):
    vectorstore.update_documents(id , docs)
def deleteData(id):
    vectorstore.delete(id)
    


