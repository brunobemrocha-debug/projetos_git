"""
3. Faça um programa que verifique o estado civil de uma pessoa.
Se a letra digitada é 

"C" (casado), 
"S" (solteiro), 
"D" (divorciado), 
"V" (viúvo), ou 
"O" (outros).

Conforme a letra escrita pelo usuário 
seu programa deve escrever o estado civil. 
Exemplo:
Usuário digita: C
Seu programa deve responder:
C - Casado

"""
estado_civil = input("Digite a letra que representa \n" \
"seu estado civil \n" \
"C. Casado\n" \
"S. Solteiro\n" \
"D. Divorciado\n" \
"V. Viúvo\n" \
"O. Outros\n"
"------>")

if (estado_civil=="C" or estado_civil=="c"):
    print("Casado")
elif (estado_civil=="D" or estado_civil=="d"):
    print("Divorciado")
elif (estado_civil=="S" or estado_civil=="s"):
    print("Solteiro")
elif (estado_civil=="V" or estado_civil=="v"):
    print("Viúvo")
elif (estado_civil=="O" or estado_civil=="o"):
    print("Outros")
else:
    print("Você digitou uma opção inválida!")
    