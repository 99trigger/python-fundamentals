lista = [4,3,6]

maior = lista[0]
posicao = 0

for i in range(len(lista)):
    if lista[i] > maior:
        maior = lista[i]
        posicao = i
        print(posicao +1)