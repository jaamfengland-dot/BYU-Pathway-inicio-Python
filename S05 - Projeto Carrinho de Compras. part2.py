"""
Autor: João Augusto Ferreira

S05 - Projeto: Carrinho de Compras

"""

# Colocando as listas vazias para armazenar os dados do usúario

compras = []
precos = []

print("Bem-vindos ao Programa de Carrinho de Compras!")

opcao = ""

# O loop começa até que o usuário escolha a opção 5

while opcao != "5":
    print("1. Adicionar item")
    print("2. Ver carrinho")
    print("3. Remover item")
    print("4. Calcular o total")
    print("5. Sair")

    opcao = input("Por favor, insira uma ação: ")

# Pedido ao usuário para armazenar os itens no carrinho

    if opcao == "1":
        item = input("Qual item você gostaria de adicionar? ")
        preco = float(input("Qual é o preço? "))

        compras.append(item)
        precos.append(preco)

        print(f"O item {item} foi adicionado ao carrinho")

# Vendo conteúdo do carrinho de compras que o usuário colocou

    elif opcao == "2":
        print("O conteúdo do carrinho de compras é:")
        for i in range(len(compras)):

# Colocando i+1 para que o usuário veja a contagem começando com 1, e não com 0

            print(i+1, compras[i], "- R$", precos[i])

# Removendo itens da lista de compras

    elif opcao == "3":
        num = int(input("Qual item você gostaria de remover? "))
        compras.pop(num-1)
        precos.pop(num-1)
        print("Item removido.")

# Calculando o total da lista de compras

    elif opcao == "4":
        total = 0
        for p in precos:
            total = total + p
        print("O preço total dos itens no carrinho de compras é de R$", total)

#Fim do loop
    elif opcao == "5":
        print("Obrigado. Até mais!")