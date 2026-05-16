"""
Autor: João Augusto Ferreira

S04 - Etapa do Projeto: Adivinhação de Palavras

"""
# Introduzindo as respostas para o jogo
# Colocando a opção para o usuário  tentar novamente

print("Bem-vindo ao jogo!")

import random

respostas = ["dormir", "desodorante", "papel", "samambaia", "mercado", "espada"]
continuar = "sim"
while continuar == "sim":

# Pegando palavras aleatorias usando a funçao random.choice

    palavra = random.choice(respostas)
    tentativas = 0
    palpite = ""


# Mostrar _ _ _ _ _
    for letra in palavra:
        print("_", end=" ")
    print()

# Pedindo palpites para o usuário até acertar

    while palpite != palavra:
        palpite = input("Qual é o seu palpite? ").lower()
        tentativas = tentativas + 1

# Erro se o usuário não seguir a quantidade de sublinhados
        if len(palpite) != len(palavra):
            print("Desculpe, o palpite precisa ter o mesmo número de letras que a palavra secreta!")
            continue

# Dica para o usuário
        print("Dica:", end=" ")


# Dar a dica para o jogador depois de cada palpite
        for i in range(len(palavra)):

            if palpite[i] == palavra[i]:
                print(palpite[i].upper(), end=" ")

            elif palpite[i] in palavra:
                print(palpite[i], end=" ")

            else:
                print("_", end=" ")

        print()

# Final com o resultado de números de tentativas
    print("Parabéns! Você acertou!")
    print(f"Você usou {tentativas} palpites!")
    
# Fazer o usuario jogar novamente
    continuar = input("Jogar novamente? Sim/Não ").lower()

print("Fim de jogo! Muito obrigado por sua participação.")
