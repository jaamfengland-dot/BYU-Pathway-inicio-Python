"""
Autor: João Augusto Ferreira

S03 - Etapa do Projeto: Jogo de aventura

"""
# Introdução da história jogo de aventura

print("""Você está em um acampamento sozinho e de repente, aparece uma pessoa mascarada
e começa a perseguir você com uma faca. Você quer CORRER, LUTAR ou ESCONDER?""")
escolha1 = input("Escolha: ").lower()

# Primeira opção CORRER, final bom

if escolha1 == "correr":
    print("""Você começa a correr, porém acaba se perdendo. Então, você descobre uma casa.
O que quer fazer? GRITAR, CONTINUAR CORRENDO ou ENTRAR?""")
    escolha2 = input("Escolha: ").lower()

# Gritar
    if escolha2 == "gritar":
        print("Você gritou e o assassino te encontrou!")

# Continuar correndo
    elif escolha2 == "continuar correndo":
        print("Você continuou correndo, e caiu! O assassino te encontrou!")

# Entrar
    elif escolha2 == "entrar":
        print("""Você entrou na casa e percebeu que ela estava cheia de armas.
Qual arma você vai escolher? MACHETE, KATANA, PISTOLA ou BAZUCA?""")
        escolha3 = input("Escolha: ").lower()

        if escolha3 == "machete":
            print("Você dá um ataque fatal com a machete! Você sobreviveu.")

        elif escolha3 == "katana":
            print("Você dá um ataque fatal com a katana! Você sobreviveu.")

        elif escolha3 == "pistola":
            print("Você dá um ataque fatal com a pistola! Você sobreviveu.")

        elif escolha3 == "bazuca":
            print("Você derrotou o inimigo, mas a explosão te matou também!")
        
        else:
            print("Opção inválida!")

    else:
        print("Opção inválida!")

# Segunda opção LUTAR, final ruim

elif escolha1 == "lutar":
    print("Você decide lutar! Você encontra: TRONCO, PEDRA e DINHEIRO!")
    escolha2 = input("Escolha: ").lower()

#Tronco
    if escolha2 == "tronco":
        print("O tronco caiu no chão! Você quer TENTAR NOVAMENTE ou DESISTIR?")
        escolha3 = input("Escolha: ").lower()

        if escolha3 == "tentar novamente":
            print("Você tentou novamente, mas foi fraco, você não sobreviveu.")

        elif escolha3 == "desistir":
            print("Você desistiu e o assassino te matou.")

        else:
            print("Opção inválida!")
#Pedra
    elif escolha2 == "pedra":
        print("Você arremessou a pedra, porém o impacto foi fraco, você quer lutar com a MÃO ou o PÉ?")
        escolha3 = input("Escolha: ").lower()

        if escolha3 == "mão":
            print("Você tentou socar, mas não foi suficiente, você não sobreviveu.")

        elif escolha3 == "pé":
            print("Você tentou chutar, mas não foi suficiente, você não sobreviveu.")

        else:
            print("Opção inválida!")
#Dinheiro
    elif escolha2 == "dinheiro":
        print("Você pegou o dinheiro e você pode... SUBORNAR ou pedir um UBER  !")
        escolha3 = input("Escolha: ").lower()

        if escolha3 == "subornar":
            print("Você tentou subornar o assassino , ele riu e te matou!")

        elif escolha3 == "uber":
            print("Você tentou chamar um uber, porém o som de notificação foi tão alto que o assassino te encontrou e te matou.")
        else:
            print("Opção inválida!")

    else:
        print("Opção inválida!")

# Terceira opção ESCONDER, final confuso

elif escolha1 == "esconder":
    print("""Você decide se esconder e o assassino está se aproximando de você, e para se protejer ao seu redor tem:
VIDEO GAME, SAPATO ou ASPIRADOR!""")
    escolha2 = input("Escolha: ").lower()

# Video game
    if escolha2 == "video game":
        print("Você ligou o videogame, e o assassino chegou perto de você e começaram a jogar!")

# Sapato
    elif escolha2 == "sapato":
        print("Você jogou o sapato, mas ele te encontrou!")

# Aspirador
    elif escolha2 == "aspirador":
        print("Você sugou a máscara dele e descobriu que o assassino era você mesmo!")

    else:
        print("Opção inválida!")

else:
    print("Opção inválida!")