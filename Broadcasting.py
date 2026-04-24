""" 
Broadcasting é um recurso poderoso do NumPy que permite realizar operações 
em matrizes com diferentes formas e tamanhos. 
Ele funciona expandindo automaticamente as dimensões da matriz menor para 
corresponder à matriz maior, facilitando a realização de operações elementares.

"""
import numpy as np

A = np.array([1, 2, 3])
B = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

C = A + B
print(C)

# O NumPy aplica broadcasting, ou seja, ele "replica" o vetor A 
# para somar com cada linha da matriz B.
# 
# Linha 1: [1,2,3] + [1,2,3] = [2,4,6]
# Linha 2: [4,5,6] + [1,2,3] = [5,7,9]
# Linha 3: [7,8,9] + [1,2,3] = [8,10,12]
