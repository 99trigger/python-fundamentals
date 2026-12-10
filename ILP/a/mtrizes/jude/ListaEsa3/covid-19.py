n,m = map(int,input().split())

matriz = []

for i in range(n):
    v = list(map(int,input().split()))
    matriz.append(v)

for i in range(len(matriz)):
    for k in range(len(matriz[i])):
        if matriz[i][k] ==0 :

            lista = [
                matriz[i-1][k],
                matriz[i+1][k],
                matriz[i][k-1],
                matriz[i][k+1]
            ]

            for o in lista:
                if o != 1:
                    print(0,0)
                    break
            else:
                print(i,k)