from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_classic.output_parsers import StructuredOutputParser ,  ResponseSchema
from langchain_core.prompts import PromptTemplate
load_dotenv()

chatModel = ChatGroq(model="openai/gpt-oss-20b")
schema = [
    ResponseSchema(name="name", description="The name of the laptop"),
    ResponseSchema(name="model", description="The model of the laptop"),
    ResponseSchema(name="price", description="The price of the laptop"),
    ResponseSchema(name="description", description="The description of the laptop")
]
parser = StructuredOutputParser.from_response_schemas(schema)
template = PromptTemplate(
    input_variables=["product"],
    template='I want to buy a new laptop. Can you provide me with the details of a good one? Please respond in JSON format with the following fields: name, model, price, description. The product is: {product} \n {format_instructions}',
    partial_variables={"format_instructions": parser.get_format_instructions()}   
)


chain = template|chatModel|parser
print(chain.invoke({"product": "laptop"}))




