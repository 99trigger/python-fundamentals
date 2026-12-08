matriz = [
    [1, 0, 1],
    [1, 1, 1],
    [0, 1, 0],
    [1, 1, 1],
    [0, 0, 1]
]

list_soma =[]
for i in range(len(matriz)):
    soma = 0
    for k in range(len(matriz[i])):
        if matriz[i][k]==1:
            soma+=1
    list_soma.append(soma)
    

maior = list_soma[0]
for i in list_soma:
    if i > maior:
        maior = i

print(maior)