#l = input().split()
#print(l[0])
#print(l[1])


matriz = [
    [2,4,6],
    [1,3,5],
    [7,8,9]
]

dados = input().split()
x = int(dados[1]) -1

if dados[0] == "l":
    for i in range(len(matriz[x])):
        print(matriz[x][i])