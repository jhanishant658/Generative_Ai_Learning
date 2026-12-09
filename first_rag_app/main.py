from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser


load_dotenv()
chatModel = ChatGroq(model="openai/gpt-oss-20b")
loader = PyPDFLoader(
    r"C:\Users\Lenovo\Documents\Nishant_Jha_Latest_Resume.pdf"
)

docs = loader.load()
splitter = RecursiveCharacterTextSplitter(chunk_size=500,
    chunk_overlap=100)
splits = splitter.split_documents(docs)
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
vectorstore = Chroma.from_documents(
    embedding=embeddings, documents=splits, persist_directory="./chroma_db"
)
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)
def doc_correction(docs):
    ans = ""
    for doc in docs :
        ans += "\n\n"
        ans += doc.page_content
    return ans
prompt_template = PromptTemplate(
    template="""
    You are an expert technical interviewer.

    Answer the user's question using ONLY the
    information provided in the context.

    If the answer is not available in the context,
    clearly say that the information is not available.

    Context:
    {docs}

    Question:
    {query}

    Answer:
    """,
    input_variables=["query", "docs"]
)
chain = (
    {
        "query": RunnablePassthrough(),
        "docs":retriever|doc_correction
    }
)|prompt_template|chatModel | StrOutputParser()
op = chain.invoke("What is the experience of Nishant Jha? and whats is his skill set")
print(op)