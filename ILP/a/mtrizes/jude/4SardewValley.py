m, n = map(int, input().split())

matriz = []
soma = 0

for i in range(m):
    v = list(map(int, input().split()))
    matriz.append(v)

dados = input().split()
x = int(dados[1]) - 1

if dados[0] == "L":
    for i in range(len(matriz[x])):
        soma += matriz[x][i]

#len(matriz) → quantidade de linhas.
#len(matriz[x]) → quantidade de elementos da linha específica.
#matriz[x][i] → acesso a cada elemento dessa linha.

elif dados[0] == "C":
    for i in range(len(matriz)):
        soma += matriz[i][x]
#Nesse caso, x permanece fixo em 2, enquanto i varia entre 0 e 1.
print(soma)