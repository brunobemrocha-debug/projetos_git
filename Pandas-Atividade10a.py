"""
Atividade 10 - 14.04.2026

1 – Carregue um dos arquivos de vinhos disponibilizados e exiba:
As 5 primeiras linhas (df.head()), 
O formato (df.shape), 
A lista de colunas e seus tipos (df.dtypes), 
Um resumo estatístico (df.describe()).


import pandas as pd
df10a = pd.read_csv("Vinhos.csv")

a) 
print(df10a.head(5)) # Mostra apenas as 5 primeiras linhas 
print("-" *50)
 id               vinho     origem  preco  avaliacao
0   1  Cabernet Sauvignon     Franca    120        4.5
1   2              Merlot     Italia     90        4.2
2   3              Malbec  Argentina     80        4.4
3   4          Chardonnay        EUA    110        4.3
4   5     Sauvignon Blanc      Chile     70        4.1
--------------------------------------------------

b) 
print(df10a.shape) 
print("-" *50)
O shape mostra: Número de linhas e Número de colunas. 
Ele retorna isso em forma de tupla:(10, 5)


c) 
print(df10a.dtypes)
print("-" *50) 
Ele retorna uma lista (na verdade, uma Series) informando o tipo de dado de cada coluna.
id             int64
vinho            str
origem           str
preco          int64
avaliacao    float64
dtype: object

d) 
print (df10a.describe()) # é usado para gerar um resumo estatístico dos dados de um DataFrame ou Series.
Por padrão (para colunas numéricas), ele retorna:

print("-" *50)

count → quantidade de valores (não nulos)
mean → média
std → desvio padrão
min → valor mínimo
25% → 1º quartil
50% → mediana
75% → 3º quartil
max → valor máximo

count  10.00000   10.000000  10.000000
mean    5.50000   97.500000   4.270000
std     3.02765   24.065882   0.188856
min     1.00000   70.000000   4.000000
25%     3.25000   81.250000   4.125000
50%     5.50000   92.500000   4.250000
75%     7.75000  107.500000   4.375000
max    10.00000  150.000000   4.600000

"""

import pandas as pd
df10a = pd.read_csv("Vinhos.csv")

print(df10a.head(5)) # Mostra apenas as 5 primeiras linhas 
print("-" *50)

