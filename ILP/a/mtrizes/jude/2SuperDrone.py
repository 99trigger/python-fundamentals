n = int(input())

matriz = []
soma = 0

for i in range(n):
    q = list(map(int,input().split()))
    matriz.append(q)

c = int(input())

for i in range(c):
    x,y = map(int,input().split())
    soma += matriz[x][y]

print(soma)

#Como já recebemos as coordenadas, não precisamos
# percorrer a matriz para encontrar o elemento