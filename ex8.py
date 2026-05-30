estoque = [] 

def ver_estoque():
    if len(estoque) == 0:
        print('Estoque vazio.')
    else:
        for i, produto in enumerate(estoque, 1):
            print(f'{i}. {produto}')


def adicionar():
    print("Adicionar Produtos")
    produto=(input("Produto novo: "))
    estoque.append([produto])
    print(f"{produto} foi adicionado.")
    pass

def retirar():
    if len(estoque) == 0:
        print("Nenhum produto para remover.")
        return
    
    print("Produtos:")
    for i, produto in enumerate(estoque, 1):
        print(f"{i} - {produto}")
    
    escolha = int(input("Digite o número do produto que deseja remover: "))
    indice = escolha - 1
    
    if 0 <= indice < len(estoque):
        print(f"Produto '{estoque[indice]}' removido do estoque!")
        del estoque[indice]
    else:
        print("Opção inválida.")
    pass

while True:
    print('\n1 - Adicionar 2 - Retirar 3 - Ver estoque 4 - Sair')
    opcao = input('Escolha: ')

    
    if opcao == "1":
        adicionar()
    elif opcao == "2":
        retirar()
    elif opcao == "3":
        ver_estoque()
    elif opcao == "4":
        print("Saindo")
        break