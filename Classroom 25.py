import numpy as np 
import time # Não precisam mais depois da 1°Configuração
import sys  # Não precisam mais depois da 1°Configuração

# Ao usar essas operações, as duas matrizes devem ter o mesmo formato. Caso contrário, você encontrará erros.
# Float 
# String 

# Adição: numpy.add(x1, x2)
# Subtração: numpy.subtract(x1, x2)
# Multiplicação: numpy.multiply(x1, x2)
# Divisão: numpy.divide(x1, x2)
# Módulo: numpy.mod(x1, x2)
# Potência: numpy.power(x1, x2)
# Raiz quadrada: numpy.sqrt(x)

a = np.array([8,4,9,2])
b = np.array([2,4,3,2.5])

print(a,b) # [8 4 9 2] [2.  4.  3.  2.5]

a = np.arange(11) # [ 0  1  2  3  4  5  6  7  8  9 10]
print(a) 
print(np.sum(a)) # 55
print(np.min(a)) # 0 
print(np.max(a)) # 10 
print(np.mean(a)) # 5.0 - Calcula a média dos valores na matriz.
print(np.median(a)) # 5.0 - Encontre a mediana dos valores na matriz.
print(np.std(a)) # 3.1622776601683795 - Devolve o desvio padrão





