n1 = int(input("Digite um número: "))
quantidade = 0

for i in range (0,n1 + 1,2):
    if i % 2 == 0:
        print(i)
        quantidade += 1

print(f"A quantiade de números encontrados é:{quantidade}")