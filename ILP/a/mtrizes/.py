

matriz = [
    [700,450,600],
    [700,780,400],
    [700,900,400]
]


for i in range(len(matriz[0])):
    soma = 0
    for k in range(len(matriz)):
        soma += matriz[k][i]

    if soma <= 700:
        print("Tudo certo")
    else:
        print(f"A coluna está {soma-2100} páginas acima do peso")
    