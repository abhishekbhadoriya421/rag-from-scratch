from embed import get_embedding
from llm import generate_answer
from db import collection

THRESHOLD = 0.6

def main():

    while True:
        question = input("Please Ask You Question \n")
        if question == 'exit':
            break
        question_vector = get_embedding(question)

        result = collection.query(query_embeddings=[question_vector],n_results=2)

        documents = result["documents"][0]
        distances = result["distances"][0]
        candidate_chunks = []
        for document,distance in zip(documents,distances):
            if(distance <= THRESHOLD):
                candidate_chunks.append(document)
        
        if(len(candidate_chunks)<=0):
            print("Answer not found")
        else:
            generated_answer = generate_answer(question,candidate_chunks)
            print(generated_answer)

main()



# When are hostel rooms allotted?
# What is the hostel fee?
# What is the capital of France?
# exit