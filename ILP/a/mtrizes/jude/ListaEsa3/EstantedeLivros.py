x,y = map(int,input().split())

matriz = []

for i in range(x):
    p = list(map(int,input().split()))
    matriz.append(p)

for i in range(len(matriz[0])):
    soma = 0
    for k in range(len(matriz)):
        soma += matriz[k][i]

    if soma <= 700*x:
        print("Tudo certo")
    else:
        print(f"A coluna está {soma - 700*x} páginas acima do peso")
