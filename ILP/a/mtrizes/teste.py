matriz = [
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 15, 25, 35],
    [12, 14, 16, 18]
]
somaH = 0
somaR = 0
x, y = map(int, input().split())

for i in range(len(matriz)):
    somaH += matriz[x][i]
    somaR += matriz[i][y]

if x > y:
    somaR -= matriz[x][y]
else:
    somaH -= matriz[x][y]

print("Harry", somaH)
print("Ron", somaR)