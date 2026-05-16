import random
numero_magico= random.randint(1,100)

palpite = -1


while palpite != numero_magico:
  palpite = int (input ("Qual é o seu palpite"))
  if palpite < numero_magico:
    print ("maior")
  elif palpite > numero_magico:
    print ("menor")
  else :
    print ("Voçe adivinhou")