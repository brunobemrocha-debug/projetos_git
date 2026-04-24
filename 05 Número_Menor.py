# 1. Faça um programa que peça dois números ao usuário 
# e mostre qual o menor número.


numero1 = int(input("Digite um número: "))
numero2 = int(input("Digite um segundo número: "))

print("=== Avaliando qual o menor número: ===")

if (numero1<numero2):
    print(f"O número {numero1} é menor que o número {numero2}.")
elif (numero1>numero2):
    print(f"O número {numero2} é menor que o número {numero1}.")
else:
    print("Ambos os números são iguais!")
    
    