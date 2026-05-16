"""
Autor: João Augusto Ferreira

S02 - Etapa do Projeto: Calculadora de Preço de Refeições

"""
# Pedindo as informações para os usuários
# Adicionando refeição para jovens e colocando refrigerante e hambúrguer

Refeição_criança = float (input ("Qual é o preço da refeição de uma criança?"))
Refeição_jovens = float(input ("Qual é o preço da refeição de um jovem?"))
Refeição_adulto= float (input ("Qual é o preço da refeição de um adulto?"))
Refrigerante = float(input ("Qual o valor do refrigerante?"))
Hambúrguer = float (input("Qual o valor do hambúrguer?"))
Número_de_crianças = int (input ("Há quantas crianças?"))
Número_de_jovens = int (input("Há quantos jovens?"))
Número_de_adultos = int (input ("Há quantos adultos?"))
Subtotal =(
  ( Número_de_crianças * Refeição_criança) 
+ ( Número_de_jovens * Refeição_jovens) 
+ ( Número_de_adultos * Refeição_adulto) 
+ (Número_de_crianças * Refrigerante) 
+ (Número_de_jovens * Refrigerante)
+ (Número_de_adultos * Refrigerante) 
+ (Número_de_crianças * Hambúrguer)
+ (Número_de_jovens * Hambúrguer) 
+ (Número_de_adultos * Hambúrguer) )

print( f"Subtotal: R$ {Subtotal:.2f}")

# Calculando o imposto e o total mediante as informações do usuário

Taxa = float (input ("Qual é a taxa de imposto sobre vendas?"))
Imposto_sobre_vendas = Subtotal * Taxa / 100
Total = Subtotal + Imposto_sobre_vendas
print( f"Imposto sobre Vendas: R$ {Imposto_sobre_vendas:.2f}")
print( f"Total: R$ {Total:.2f}")

# Pedindo o valor do pagamento e calculando

Pagamento = float (input("Qual é o valor do pagamento?"))
Valor = Pagamento - Total
print( f"Troco: R$ {Valor:.2f}")