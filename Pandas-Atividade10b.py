""" 
Atividade 10 - 14.04.2026

2 – Neste mesmo data frame aplique df.describe().T 

print df.describe().T 
# Ele gira (transpõe) a tabela gerada pelo describe() para facilitar a leitura.

  count   mean        std   min     25%    50%      75%    max
id          10.0   5.50   3.027650   1.0   3.250   5.50    7.750   10.0
preco       10.0  97.50  24.065882  70.0  81.250  92.50  107.500  150.0
avaliacao   10.0   4.27   0.188856   4.0   4.125   4.25    4.375    4.6

"""

import pandas as pd
df10b = pd.read_csv("Vinhos.csv")

print(df10b.describe().T)
print("-" *50)