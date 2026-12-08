n, m = map(int, input().split())

matriz = []

for i in range(n):
    lista = list(map(int, input().split()))
    matriz.append(lista)

soma = 0 

for i in range(n):
    for k in range(m):
        soma += matriz[i][k]

print(soma)
##############################3


matriz = [
    [2, 4, 6],
    [1, 3, 5],
    [7, 8, 9]
]
soma = 0

for i in range(len(matriz)):
    soma += matriz[i]
