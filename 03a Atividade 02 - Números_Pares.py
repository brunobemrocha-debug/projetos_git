""" 
1 Desenvolva um  programa em Python que utilize os comandos aprendidos para identificar e
exibir todos os números pares entre 1 e 100.

"""

numero_par=[]
for i in range (1,101,2):
    numero_par.append(i)

print(f" Os números pares encontrados de 1 a 100 são {numero_par}")

# Opção 2 

numero_par=[]
for i in range (1,101):
    if i%2==0:
        numero_par.append(i)

print(f" Os números pares encontrados de 1 a 100 são {numero_par}")
