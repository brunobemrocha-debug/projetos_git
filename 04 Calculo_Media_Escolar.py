# Crie um programa em Python que peça ao usuário três notas 
# calcule a média dessas notas e mostre o resultado na tela. 
# Em seguida, o programa deve informar a situação do aluno com 
# base na média: 
# se for maior ou igual a 7 
# o aluno está aprovado; 
# se for maior ou igual a 5 e menor que 7, 
# está em recuperação; 
# e se for menor que 5, está reprovado. 
# Para resolver o exercício, 
# utilize as estruturas condicionais if, elif e else.


n1=float(input("Digite a primeira nota: "))
n2=float(input("Digite a segunda nota: "))
n3=float(input("Digite a terceira nota: "))
n4=float(input("Digite a quarta nota: "))
media=(n1+n2+n3+n4)/4
print(media)

if media >= 7 :      
    print("Aprovado!Parabéns. Não fez mais que a sua obrigação")
elif media >= 5 :
    print("Recuperação!Que pena, estude mais.")
else:
    print("Reprovado!Não precisa nem falar nada né!")


