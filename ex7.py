def calcular_gorjeta():
    total = float(input("Digite o total da conta: "))
    gorjeta = float(input("Digite a porcentagem de gorjeta: "))

    percentual = total * (gorjeta / 100)
    total_compra = total + percentual

    print("Valor da gorjeta:", percentual)
    print("Total com gorjeta:", total_compra)

calcular_gorjeta( )