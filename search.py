import numpy as np 
from embed import get_embedding
from llm import generate_answer


THRESHOLD = 0.4

def main():
    chunks = [
        "Fee payment has to be done online",
        "The re-appear exam form must be filled by 15 March",
        "Hostel rooms are allotted in July",
        "Admission requires the original marksheet",
    ]

    chunks_arr = []
    chunks_vector =[]
    for chunk in chunks:
        chunk_vector = get_embedding(chunk)
        chunks_vector.append(chunk_vector)
        chunks_arr.append(chunk)

    while True:
        question = input("Please Ask You Question \n")
        if question == 'exit':
            break
        question_vector = get_embedding(question)

        result = []
        for chunk,chunk_vector in zip(chunks_arr,chunks_vector):
            score = np.dot(question_vector,chunk_vector)
            result.append((score,chunk))

        result.sort(reverse=True)

        candidate_chunks = []
        for score,chunk in result[:2]:
            if(score>= THRESHOLD):
                candidate_chunks.append(chunk)
        
        if(len(candidate_chunks)<=0):
            print("Answer not found")
        else:
            generated_answer = generate_answer(question,candidate_chunks)
            print(generated_answer)

main()