""" 

id,vinho,origem,preco,avaliacao
1,Cabernet Sauvignon,Franca,120,4.5
2,Merlot,Italia,90,4.2
3,Malbec,Argentina,80,4.4
4,Chardonnay,EUA,110,4.3
5,Sauvignon Blanc,Chile,70,4.1
6,Pinot Noir,Franca,150,4.6
7,Syrah,Australia,95,4.2
8,Riesling,Alemanha,85,4.3
9,Zinfandel,EUA,100,4.0
10,Tempranillo,Espanha,75,4.1

Comando	Resultado
df.head()	5 linhas
df.head(10)	10 linhas
df.head(len(df))	todas
print(df)	todas

import pandas as pd

df=pd.read_csv("Vinhos.csv")
print(df)
print(df.head()) # Mostra apenas as 5 primeiras linhas 
print(df.head(10))
print(df.head(len(df))) # len(df) = quantidade total de linhas
print(df.tail())

df2 = df.describe() 
# Mostra um resumo estatístico automático 
# dos dados numéricos do DataFrame.

# Metrica	Significado
# count	quantidade de valores
# mean	média
# std	desvio padrão
# min	menor valor
# 25%	1º quartil
# 50%	mediana
# 75%	3º quartil
# max	maior valor
# print(df2)

# df3 = df.info()
# print(df3)

df4 = list(df.columns)
print(df4)

"""




