# or 

camiseta=1200.00
calca=1400.00
saldo=500.00
crédito=1000.00
total=saldo+crédito

opcao_compras=input("1. Camiseta\n2. Calça")
if (opcao_compras == "1" ):
    if (saldo >= camiseta or crédito >= camiseta or total >= camiseta):
        print("Parabéns pela Compra.")
elif (opcao_compras == "2" ):
    if (saldo >= calca or crédito >= calca or total >= calca):
        print("Parabéns pela Compra.")
