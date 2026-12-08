f, c = map(int, input().split())

matriz = []

for i in range(f):
    a = list(map(int, input().split()))
    matriz.append(a)

for i in range(len(matriz)):
    for k in range(len(matriz[i])-1):
        if matriz[i][k] == 0 and matriz[i][k+1] == 0:
            print(f"Fileira: {i+1}")
            print(f"Assentos: {k+1} e {k+2}")