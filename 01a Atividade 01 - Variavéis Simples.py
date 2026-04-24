""" 
01 Variáveis Simples
Crie três variáveis e peça elas para o usuário: 
- Uma Chamada cidade que guarde o nome da cidade; 
- Uma chamada ano que guarde o ano atual ; 
- Uma chamada temperatura que guarde um valor numérico representando a temperatura média da sua cidade; 
"""

cidade=input("Digite o nome da cidade onde mora atualmente: ")
ano=int(input("Digite o ano atual(Apenas números): "))
temperatura=float(input("Digite a temperatura do dia de hoje em C° da sua cidade: "))

print(f"A cidade onde você mora atualmente é: {cidade}")
print(f" O ano atual é: {ano}")
print(f" A temperatura do dia de hoje em C° da sua cidade é: {temperatura} °C")
# Opçao de código:
# print(f"A temperatura do dia de hoje é: {temperatura:.2f} °C")


