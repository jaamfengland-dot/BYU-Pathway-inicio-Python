amigos = [] 
nome = None
while nome !="fim":
     nome = input ("digite o nome de seu amigo:")
     if nome  != "fim":
          amigos.append(nome)

print()
print ("seus amgos sao:")
for amigo in amigos:
     print (amigo)
    

recibos = [12.24, 18.50, 4.99, 21.75]

execucao_total = 0

for recibo in recibos:
    execucao_total = execucao_total + recibo

# Para mostrar o total
print(f"O total é: {execucao_total:.2f}") # Isso mostrará o seguinte: O total é: 57.48
