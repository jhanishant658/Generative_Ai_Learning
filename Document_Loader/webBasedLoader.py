from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://www.geeksforgeeks.org/python-programming-language/")
docs = loader.load()
print(docs[0].page_content)