"""
Autor: João Augusto Ferreira

S06 - Projeto: Análise de Dados

"""
# Variáveis gerais
vida_maxima = -1
vida_minima = 9999
pais_maxima  = ""
pais_minima = ""
ano_maxima = 0
ano_minima = 0

# Variáveis para o ano que o usuário escolher
soma = 0
quantidade = 0
vida_max_ano = -1
pais_max_ano = ""
vida_min_ano = 9999
pais_min_ano = ""

ano_desejado_do_usuario = int(input("Digite o ano de interesse de 1751 até 2019: "))

with open("expectativa-de-vida.csv", encoding='utf-8') as f:
    next(f)  # pular a primeira linha 

    for linha in f:
        partes = linha.strip().split(",")
        
        # Guardando os dados da linha 
        pais = partes[0]
        ano = int(partes[2])
        vida = float(partes[3])

        # Expectativa de vida máxima geral
        if vida > vida_maxima:
            vida_maxima = vida
            pais_maxima = pais

        # Expectativa de vida minima geral
        if vida < vida_minima:
            vida_minima = vida
            pais_minima = pais
            ano_minima = ano

        # Calculando o ano escolhido que o usuario escolheu
        if ano == ano_desejado_do_usuario:
            soma += vida
            quantidade += 1
            
            # Maior ano escolhido pelo usuario
            if vida > vida_max_ano:
                vida_max_ano = vida
                pais_max_ano = pais

             # Menor ano escolhido pelo usuario
            if vida < vida_min_ano:
                vida_min_ano = vida
                pais_min_ano = pais

# Cálculo da média 
total = soma / quantidade

# Mostrando os resultados
print(f"A expectativa de vida máxima geral é: {vida_maxima} de {pais_maxima} em {ano_maxima}.")
print(f"A expectativa de vida mínima geral é: {vida_minima} de {pais_minima} em {ano_minima}.")

print(f"Para o ano de {ano_desejado_do_usuario}:")

print(f"A média da expectativa de vida em todos os países era de {total:.2f}.")
print(f"A expectativa de vida máxima estava em {pais_max_ano}, com {vida_max_ano}.")
print(f"A expectativa de vida mínima estava em {pais_min_ano}, com {vida_min_ano}.")