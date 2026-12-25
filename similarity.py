import numpy as np

fees = np.array([9,1])
exam = np.array([2,9])
question = np.array([8,1])
big_exam = np.array([20, 90])

print(np.dot(question,fees))
print(np.dot(question,exam))
print("big_exam:",np.dot(big_exam,question))


print(np.linalg.norm(fees))
print(np.linalg.norm(big_exam))

# Cosine similarity: dot product ko dono vectors ki lambai se divide karke sirf disha compare karte hain, taaki bade numbers se result galat na ho.
# In the project , chromaDB does this internally 
def similarity(a,b):
    return np.dot(a,b)/(np.linalg.norm(a) * (np.linalg.norm(b) ))



print(similarity(question,fees))
print(similarity(exam,big_exam))