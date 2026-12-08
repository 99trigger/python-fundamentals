n = int(input())

matriz = []
for i in range(n):
    p = list(map(int,input().split()))
    matriz.append(p)

x,y = map(int,input().split())
somaHX = 0
somaRY = 0

for i in range(len(matriz[x])):
    somaHX += matriz[x][i]

for i in range(len(matriz)):
    somaRY += matriz[i][y]

if x > y:
    print(f"Harry {somaHX}")
    print(f"Ron {somaRY-matriz[x][y]}")

else:
    print(f"Harry {somaHX-matriz[x][y]}")
    print(f"Ron {somaRY}")