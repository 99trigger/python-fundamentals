n ,m = map(int,input().split()) #n =linha m =colunas

matriz = []
soma = 0

for i in range(n):
    t = list(map(int,input().split()))
    matriz.append(t)

p = int(input())

for i in range(len(matriz)):
    for k in range(len(matriz[i])):
        if p == matriz[i][k]:
            soma +=1

print(f"Ash pegou {soma} pokemon")
