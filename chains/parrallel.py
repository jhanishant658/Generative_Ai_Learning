from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_groq import ChatGroq
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

load_dotenv()

model1 = ChatGroq(model="openai/gpt-oss-20b")

# Proper way to initialize ChatHuggingFace
llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",  # Ya apna local folder path
    task="text-generation",
    pipeline_kwargs={"max_new_tokens": 120},
)
model2 = ChatHuggingFace(llm=llm)


prompt1 = PromptTemplate(
    input_variables=["role"],
    template="You are a recruiter. Please make a resume for a role of {role}",
)

prompt2 = PromptTemplate(
    input_variables=["role"],
    template=(
        "You are a recruiter. Please tell me what I should learn for a role of"
        " {role}"
    ),
)
# parallel chaining 
parallel_chain = RunnableParallel(
    resume=prompt1 | model1 | StrOutputParser(),
    learning=prompt2 | model2 | StrOutputParser(),
)

prompt3 = PromptTemplate(
    input_variables=["resume", "learning"],
    template=(
        "I have a resume of a candidate:\n{resume}\n\nAnd I have a learning"
        " path for this role:\n{learning}\n\nPlease tell me if this candidate"
        " is suitable for this role or not."
    ),
)

sequential_chain = prompt3 | model1 | StrOutputParser()
final_chain = parallel_chain | sequential_chain

res = final_chain.invoke({"role": "AI Engineer"})
print(res)
