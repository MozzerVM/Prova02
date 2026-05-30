total = 0

while True :
    preco = float(input("Digite digite o preço do produto: "))
    if preco == 0:
        break
    
    elif preco < 0:
        print ("Digite um valor válido: ")
    
    else: total += preco
    print (f"Seu total de compra é:{total}")