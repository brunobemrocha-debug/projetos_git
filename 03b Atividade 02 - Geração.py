""" 

2.Faça um programa que peça para n
pessoas a sua idade, ao final o programa deverá mostrar a quantidade de pessoas
por geração (Em 2025):

Geração Beta (a partir de 2025): 0 a 1 ano.
Geração Alfa (2011-2024): 2 a 14 anos.
Geração Z (1997-2010): 15 a 29 anos.
Millennials
ou Geração Y (1981-1996): 30 a 45 anos.
Geração X (1965-1980): 46 a 61 anos.
Baby Boomers (1946-1964): 62 a 80 anos.
Silent
Generation (1925-1945): 81 a 101 anos.

"""
# Entrada: quantidade de pessoas
n = int(input("Quantas pessoas deseja cadastrar? "))

# Contadores de cada geração
beta = 0
alfa = 0
gen_z = 0
millennials = 0
gen_x = 0
boomers = 0
silent = 0

# Loop para coletar as idades
for i in range(n):
    idade = int(input(f"Digite a idade da pessoa {i+1}: "))

    # Classificação por geração
    if idade >= 0 and idade <= 1:
        beta += 1
    elif idade >= 2 and idade <= 14:
        alfa += 1
    elif idade >= 15 and idade <= 29:
        gen_z += 1
    elif idade >= 30 and idade <= 45:
        millennials += 1
    elif idade >= 46 and idade <= 61:
        gen_x += 1
    elif idade >= 62 and idade <= 80:
        boomers += 1
    elif idade >= 81 and idade <= 101:
        silent += 1
    else:
        print("Idade fora da faixa considerada.")

# Saída: resultados
print("\nQuantidade de pessoas por geração:")
print(f"Geração Beta: {beta}")
print(f"Geração Alfa: {alfa}")
print(f"Geração Z: {gen_z}")
print(f"Millennials (Geração Y): {millennials}")
print(f"Geração X: {gen_x}")
print(f"Baby Boomers: {boomers}")
print(f"Silent Generation: {silent}")


