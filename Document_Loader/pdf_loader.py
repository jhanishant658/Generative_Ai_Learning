from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
    r"C:\Users\Lenovo\Downloads\NISHANT_JHA.pdf"
)

docs = loader.load()

print(docs[0].page_content)