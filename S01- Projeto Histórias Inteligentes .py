
"""
Autor: João Augusto Ferreira

S01- Projeto:Histórias Inteligentes 

"""

# Pedindo as palavras para os usuários.

adjetivo = input("Digite um adjetivo: ")
animal = input("Digite um animal: ")
verbo_1 = input("Digite o primeiro verbo: ")
exclamacao = input("Digite uma exclamação: ")
verbo_2 = input("Digite o segundo verbo: ")
verbo_3 = input("Digite o terceiro verbo: ")
pais = input("Digite nome de um país: ")
restaurante = input("Digite nome de um restaurante: ")
carne = input("Digite nome de uma carne exótica: ")
remedio = input("Digite nome de um remédio: ")
cor = input ("Digite uma cor de cabelo: ")

# Deixando palavras em maiúsculo.

exclamacao = exclamacao.upper()
carne = carne.upper()

# Deixando somente a primeira letra em maiúsculo.
pais = pais.capitalize()

# Contando a história proposta pela atividade e acresentando mais ações.
# Eu adicionei uma continuação para a história incluindo país,restaurante, carne , cor e remédio para deixar a história mais divertida e criar mais conteúdo.

print(f"""Outro dia, eu estava em apuros. Tudo começou quando vi um
{animal} muito {adjetivo} {verbo_1} no corredor. {exclamacao}! Eu gritei. Mas tudo
que consegui pensar foi em {verbo_2} várias vezes. 
Por um milagre, isso fez com que a criatura parasse, mas não antes de tentar {verbo_3} bem na frente da minha família.
Porém, hoje eu nunca imaginaria que algo tão louco aconteceria. Eu estava viajando para outro país que era {pais} 
junto com meus pais e meus primos.Fomos a um restaurante chamado {restaurante}.
Era um lugar bom e grande, porém quando olhei o menu, e vi uma carne que nunca tinha visto, era carne de {carne}!
No momento eu e meus primos ficamos completamente em choque, e obviamente eu comprei. Mas depois fiquei completamente mal, 
ao ponto em que meu cabelo mudou para a cor {cor}, que foi uma reação causada pela carne.
Fui ao médico imediatamente e ele me deu {remedio}, que imediatamente curou minha dor,e assim aprendi uma grande lição ,
que nem toda curiosidade precisa ser satisfeita pelo estômago """)

