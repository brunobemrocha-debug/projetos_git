""" 
Desafio 01
Um posto está vendendo combustíveis com a seguinte tabela de descontos: 

Álcool:
->até 20 litros, desconto de 3% no preço total;
->acima de 20 litros, desconto de 5% no preço total.

Gasolina:
->até 20 litros, desconto de 4% no preço total;
->acima de 20 litros, desconto de 6% no preço total.

Escreva um algoritmo que leia o número de litros vendidos e o tipo de combustível 
(codificado da seguinte forma: 

A-álcool, G-gasolina)

calcule e imprima o valor a ser pago pelo cliente 
sabendo-se que o preço do litro da gasolina é R$ 5,50 
e o preço do litro do álcool é R$ 3,89.

# Usar Condicionais de decisão

"""

comprador=input("Olá, Informe seu nome para uma melhor experiência no atendimento: ")
print(f"Olá, {comprador}, Tudo bem ? Bem-Vindo ao Posto de Combustível Ipiranga Motors. É um prazer recebê-lo. ")
print(f"Me diga {comprador} qual tipo de combustível deseja abastecer? (A-Álcool ou G-Gasolina)")

tipo_combustivel=input(f"Digite o tipo de combustível desejado: ") 

litros_vendidos=float(input(f"Digite a quantidade de litros comprados: "))

if tipo_combustivel == "A" or tipo_combustivel == "a":
    if litros_vendidos <= 20:
        valor_total = litros_vendidos * 3.89
        desconto = valor_total * 0.03
        valor_final = valor_total - desconto
    else:
        valor_total = litros_vendidos * 3.89
        desconto = valor_total * 0.05
        valor_final = valor_total - desconto
        
elif tipo_combustivel == "G" or tipo_combustivel == "g":
    if litros_vendidos <= 20:
        valor_total = litros_vendidos * 5.50
        desconto = valor_total * 0.04
        valor_final = valor_total - desconto
    else:
        valor_total = litros_vendidos * 5.50
        desconto = valor_total * 0.06
        valor_final = valor_total - desconto
        
print(f"O valor total a ser pago pelo cliente {comprador} é: R$ {valor_final:.2f}")





