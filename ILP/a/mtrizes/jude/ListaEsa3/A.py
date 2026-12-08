n, m = map(int, input().split())

matriz = []
encontrado = False

for i in range(n):
    a = list(map(int, input().split()))
    matriz.append(a)

for i in range(1, len(matriz)-1):
    for k in range(1, len(matriz[i])-1):

        lista = [
            matriz[i-1][k],
            matriz[i+1][k],
            matriz[i][k-1],
            matriz[i][k+1]
        ]

        for v in lista:
            if v % 2 == 0:
                break
        else:
            encontrado = True

if encontrado:
    print("Ufa!")
else:
    print("Socorro!")