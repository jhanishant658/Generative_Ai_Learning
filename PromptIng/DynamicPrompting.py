from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()


chatModel = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
# Static Prompts 
output = chatModel.invoke("What is the capital of India")
print(output.content)
# Dynamic Prompts 
template = PromptTemplate(
    template="""You are an expert technical interviewer.

Generate {number_of_questions} interview
questions for the following candidate:

Name: {candidate_name}
Skills: {skills}
Experience: {experience_level}
Topic: {topic}

Instructions:
1. Questions should match the candidate's level.
2. Start with basic questions.
3. Gradually increase difficulty.
4. Include practical scenario-based questions.
5. Do not provide answers.

Return the questions in numbered format.""",
    input_variables=["number_of_questions", "candidate_name", "skills", "experience_level", "topic"]
)
number_of_questions = 5
candidate_name = "Nishant"
skills = "Python, Java, SQL"
experience_level = "Fresher"
topic = "Data Structures and Algorithms"
prompt = template.format(
    number_of_questions=number_of_questions,
    candidate_name=candidate_name,
    skills=skills,
    experience_level=experience_level,
    topic=topic
)
print(prompt)
output = chatModel.invoke(prompt)
print(output.content)