"""
Autor: João Augusto Ferreira

S05 - Projeto: Carrinho de Compras

"""
# Colocando as listas vazias para armazenar os dados do usúario

compras = []
precos = []

# Pedido ao usúario para adicionar os itens no carrinho

item = input("Qual item você gostaria de adicionar? ")
preco = float(input(f"Qual é o preço de '{item}'? "))

compras.append(item)
precos.append(preco)

print(f"O item '{item}' foi adicionado ao carrinho.")
