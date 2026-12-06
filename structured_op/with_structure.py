from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

chatModel = ChatGroq(model="openai/gpt-oss-20b")
json_schema = {
   "title": "ProductDetail",
    "description": "Details of a recommended laptop product.",
    
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "model": {"type": "string"},
        "price": {"type": "number"},
        "description": {"type": "string"},
    },
    "required": ["name", "model", "price", "description"]
}
model = chatModel.with_structured_output(json_schema)
res = model.invoke("I want to buy a new laptop. Can you provide me with the details of a good one?")
print(res)