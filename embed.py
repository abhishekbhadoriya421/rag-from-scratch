import ollama 
import numpy as np

def get_embedding(input):
    result = ollama.embed(model="embeddinggemma",input=input)
    # print(result)
    return result.embeddings[0]


# vector1 = get_embedding("Fee payment has to be done online")
# vector2 = get_embedding("When do I have to pay?")
# vector3 = get_embedding("The re-appear exam form must be filled by 15 March")
# # print(vector)
# # print("Print LingAlg Vector")
# # print(np.linalg.norm(vector))

# print(np.dot(vector1,vector2))
# print(np.dot(vector2,vector3))
