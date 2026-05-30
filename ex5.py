filmes = []

f1 = input("Digite um filme: ")
f2 = input("Digite um filme: ")
f3 = input("Digite um filme: ")
f4 = input("Digite um filme: ")
f5 = input("Digite um filme: ")


filmes = [f1, f2, f3, f4, f5]


print("lista de filmes:")
for i, item in enumerate(filmes, start=1):
    print(f"{i}. {item}")
    
print ("foram adicionados", len(filmes), "filmes")