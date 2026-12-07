from langchain_text_splitters import RecursiveJsonSplitter
import json

json_splitter = RecursiveJsonSplitter(
    max_chunk_size=150
)
with open("products.json", "r") as f:
    data = json.load(f)
splitted_json = json_splitter.split_json(json_data = data , convert_lists=True)
print(splitted_json)
print("first product details")
print(splitted_json[0])
print(splitted_json[1])