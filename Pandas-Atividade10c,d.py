""" 
Atividade 10 - 14.04.2026

3 – Adicione pelo menos 20 valores vazios espalhados pelas colunas em um dataFrame cópia, após isso use o .isnull() com .sum() para ver como ficou a dispersão de vazios

Atividade 10 - 14.04.2026


4 – Nesse dataFrame cópia utilize o df.describe().T e o compare com o do dataFrame orginal 
# describe() serve para gerar um resumo estatístico automático 
# dos dados de um DataFrame ou Series.
# Ela analisa os dados e retorna informações como:


import pandas as pd
df10c= pd.read_csv("Vinhos.csv")

df10c_copy = df10c.copy()
print(df10c_copy)


print(df10c_copy.isnull().sum())
# Cada número mostra quantos valores vazios (NaN) existem por coluna

id           0
vinho        0
origem       0
preco        0
avaliacao    0
dtype: int64


print((df10c_copy.isnull().sum() / len(df10c_copy)) * 100)
# Se quiser ver em porcentagem:

# Opção Vinícius 
np.random.choice(df10c_copy.colums,size=20)
np.random.choice(df10c_copy.index,size=20)
linhas_vazias=np.random.choice(df10c_copy.colums,size=20)
colunas_vazias=np.random.choice(df10c_copy.colums,size=20)
for i, j in zip (linhas_vazias, colunas_vazias):
    df10c_copy.loc[i,j]=None
print((df10c_copy.isnull().sum() / len(df10c_copy)) * 100)
print("-" *50)

# Opção Prof Breno

for _ in range(20):
    i = np.random.randint(0, df10c_copy.shape[0])
    j = np.random.randint(0, df10c_copy.shape[1])
    df10c_copy.iat[i,j] = np.nan
    
print("Valores nulos por Coluna:")

print(df10c_copy.isnull().sum())

Valores nulos por Coluna:
id           3
vinho        2
origem       2
preco        6
avaliacao    5
dtype: int64

"""

import pandas as pd
import numpy as np

df10c= pd.read_csv("Vinhos.csv")

df10c_copy = df10c.copy()
print(df10c_copy)
print("-" *50)

for _ in range(20):
    i = np.random.randint(0, df10c_copy.shape[0])
    j = np.random.randint(0, df10c_copy.shape[1])
    df10c_copy.iat[i,j] = np.nan
    
print("Valores nulos por Coluna:")

print(df10c_copy.isnull().sum())

print("-"*50)

print(df10c.describe().T.compare(df10c_copy.describe().T)) 
# Nesse dataFrame cópia utilize o df.describe().T e o compare com o do dataFrame orginal
#           count         mean                   std              min           25%          50%            75%            max       
#          self other   self      other       self      other  self other    self  other  self other     self   other   self  other
# id         10.0   7.0   5.50   5.857143   3.027650   3.532165   NaN   NaN   3.250   3.00  5.50   7.0    7.750   8.500    NaN    NaN
# preco      10.0   6.0  97.50  93.333333  24.065882  10.801234  70.0  80.0  81.250  86.25   NaN   NaN  107.500  98.750  150.0  110.0
# avaliacao  10.0   6.0   4.27   4.316667   0.188856   0.222860   NaN   NaN   4.125   4.20  4.25   4.3    4.375   4.475    NaN    NaN




