import ollama 
import numpy as np

def get_embedding(input):
    result = ollama.embed(model="embeddinggemma",input=input)
    return result.embeddings[0]

