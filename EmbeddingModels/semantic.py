# Embedding Models is used when you want to compare two or more things and you want to get similarity scores between them.

from langchain_huggingface import HuggingFaceEmbeddings

from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv
load_dotenv()

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

documents =[
    "Virat Kohli is the Indian Cricketer and he is currently best batsman in the world",
    "Dhoni is the former Indian Cricketer and he is best wicket keeper in the world",
    "Sachin Tendulkar is the former Indian Cricketer and he is also known as God of Cricket",
    "Jaspreet Bumrah is the Indian Cricketer and he is best fast bowler in the world",
    "Rohit Sharma is the Indian Cricketer and he is best opening batsman in the world"
]
query = "Who is the best batsman in the world?"
embedding_query = embeddings.embed_query(query)
embedding_documents = embeddings.embed_documents(documents)
similarity_scores = cosine_similarity([embedding_query], embedding_documents)
print(similarity_scores)
best_match_index = 0;
for i in range(len(similarity_scores[0])):
    if similarity_scores[0][i] > similarity_scores[0][best_match_index]:
        best_match_index = i
if(similarity_scores[0][best_match_index] <0.45):
    # For better match 
    print("Sorry I don't know the answer of your question ")
else :
    print(documents[best_match_index])