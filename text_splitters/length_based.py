from langchain_text_splitters import CharacterTextSplitter

text_splitter = CharacterTextSplitter(
    separator=" ",
    chunk_size=10,
    chunk_overlap=0
)
docs = text_splitter.split_text("Hello, my dog is cute")
print(docs)
print(len(docs))
print(type(docs))
