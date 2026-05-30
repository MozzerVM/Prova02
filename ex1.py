filme = input("Digite o filme: ")
ingresso = float(input("Digite o valor do ingresso: "))
quantidade = int(input("Digite a quantidade de ingressos comprados: "))

total = ingresso * quantidade


print (f"Filme escolhido foi:{filme}")
print (f"O valor unitário do ingresso:{ingresso}")
print (f"A quantidade de ingressos foi:{quantidade}")
print (f"Valor total: {total}")