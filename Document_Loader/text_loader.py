from langchain_community.document_loaders import TextLoader

loader = TextLoader("cricket.txt")

documents = loader.load()

print(documents[0].page_content)