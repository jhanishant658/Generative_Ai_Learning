from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
  
    chunk_size=100,
    chunk_overlap=0
)
text = """Hello, my dog is cute. I love my dog very much. My dog is very friendly and playful. He loves to play fetch and go for walks. I take him to the park every weekend.
 my dog name says hello to everyone by his hands"""
 
splitted_text = text_splitter.split_text(text)
print(splitted_text)