import numpy as np 
from embed import get_embedding





def main():
    chunks = [
        "Fee payment has to be done online",
        "The re-appear exam form must be filled by 15 March",
        "Hostel rooms are allotted in July",
        "Admission requires the original marksheet",
    ]

    question = input("Please Ask You Question \n")
    question_vector = get_embedding(question)

    result = []
    for chunk in chunks:
        chunk_vector = get_embedding(chunk)
        score = np.dot(question_vector,chunk_vector)
        result.append((score,chunk))

    result.sort(reverse=True)

    for score,chunk in result[:2]:
        print(round(score,2),chunk)

main()