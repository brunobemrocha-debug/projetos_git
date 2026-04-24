# Exercício - Criar uma Calculadora
# Que recebe dois números e entrega os resultados
# Soma, Multiplicação, Divisão, Expoente e Resto

nota1=float(input("Digite o primeiro número"))
nota2=float(input("Digite o segundo número"))

# soma=nota1+nota2
# ou # Nesse caso não tem a necessidade de criar uma variável 
# print(f"{nota1}+{nota2}=\n {(nota1+nota2)}")

# soma=nota1+nota2
# subtracao=nota1-nota2 #ou # print(nota1,"-",nota2,"="subtracao)
# multiplicacao=nota1*nota2
# expoente=nota1**nota2
# resto=nota1%nota2

nota1 = 0
nota2 = 0

opcao = int(input("Digite o numero da opção desejada\n 
"1. Adição\n" \
"2. Subtração\n" \
"3. Divisão\n" \
"4. Multiplicação\n" \
"5. Restante da divisão\n" \
"6. Expoente\n"

"------>"))

if (opcao ==1): # Adição
    nota1=float(input("Digite o primeiro número:"))
    nota2=float(input("Digite o segundo número:"))
    print(f"{nota1}+{nota2}={(nota1+nota2)}")
    
elif (opcao ==2):#Subtração
    nota1=float(input("Digite o primeiro número:"))
    nota2=float(input("Digite o segundo número:"))
    print(f"{nota1}-{nota2}={(nota1-nota2)}")
    
elif (opcao ==3):# Multiplicação
    nota1=float(input("Digite o primeiro número:"))
    nota2=float(input("Digite o segundo número:"))
    print(f"{nota1}*{nota2}={(nota1*nota2)}")
    
elif (opcao ==4):# Divisão 
    nota1=float(input("Digite o primeiro número:"))
    nota2=float(input("Digite o segundo número:"))
    print(f"{nota1}/{nota2}={(nota1/ota2)}")
    
elif (opcao ==5): # Expoente 
    nota1=float(input("Digite o primeiro número:"))
    nota2=float(input("Digite o segundo número:"))
    print(f"{nota1}**{nota2}={(nota1)**(nota2)}")
   
elif (opcao ==6):# Restante da Divisão 
    nota1=float(input("Digite o primeiro número:"))
    nota2=float(input("Digite o segundo número:"))
    print(f"{nota1}${nota2}={(nota1)%(nota2)}")

else:
    print("Você digitou um valor inválido!!!")
    
print(f"{nota1}+{nota2}=soma")
print(f"{nota1}-{nota2}=subtracao")
print(f"{nota1}*{nota2}=multiplicacao")
print(f"{nota1}**{nota2}=expoente")
print(f"{nota1}**{nota2}=resto")