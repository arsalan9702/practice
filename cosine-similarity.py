import math

A = [1, 2, 3]
B = [2, 1, 3]

dot=0

for i in range(len(A)):
    dot += A[i]*B[i]

mag_A=0
for x in A:
    mag_A += x*x
mag_A = math.sqrt(mag_A)

mag_B=0
for x in B:
    mag_B += x*x
mag_B = math.sqrt(mag_B)

cosine_similarity = dot/(mag_A * mag_B)

print("Cosine similarity: ", cosine_similarity)