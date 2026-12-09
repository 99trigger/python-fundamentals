
for i in range(1,5):
    for j in range(i):
        print(i, end=" ")
    print()


#1
#2 1
#3 
#
#
#
#
#
#
#

for i in range(3):
    for k in range(4):
        print(0, end=" ")
    print()



    matriz = [
    [10,20,30],
    [40,50,60],
    [70,80,90]
]

matriz[1][0] = 100

print(matriz)

matriz = [
    [5,8,2],
    [9,3,7],
    [4,6,1]
]

print(matriz[1][2])
print(matriz[2][0])

matriz[1][1] = 100

print(matriz[1])


matriz = [
    [2, 4, 6],
    [1, 3, 5],
    [7, 8, 9]
]


soma = 0

for i in range(len(matriz)):
    for k in range(len(matriz[i])):
        soma+=matriz[i][k]

print(soma)
print(i)
print(k)





n,m = map(int,input().split())

matriz = []

for i in range(n):
    lista = list(map(int, input().split()))
    matriz.append(lista)
        
print(matriz)



n,m = map(int,input().split())

matriz = []

soma = 0

for i in range(n):
    lista = list(map(int,input().split()))
    matriz.append(lista)

print(matriz)

for i in range(n):
    for k in range(m):
        soma += matriz[i][k]

print(soma)






matriz = [
    [2, 4, 6],
    [1, 3, 5],
    [7, 8, 9]
]



for i in range(len(matriz)):
    soma = 0
    
    for k in range(len(matriz[i])):
        soma += matriz[i][k]

    print(soma)

matriz = [
    [2, 4, 6],
    [1, 3, 5],
    [7, 8, 9]
]

for i in range(len(matriz[0])):
    soma = 0

    for k in range(len(matriz)):
        soma += matriz[k][i]

    print(soma)



n,m = map(int,input().split())

matriz = []

for i in range(n):
    lista = list(map(int,input().split()))
    matriz.append(lista)

for i in range(len(matriz[0])):
    soma = 0
    for k in range(len(matriz)):
        soma += matriz[k][i]

    print(soma)
        

n , m = map(int,input().split())

matriz = []

for i in range(n):
    lista = list(map(int,input().split()))
    matriz.append(lista)

x = int(input())

for i in range(len(matriz)):

    for k in range(len(matriz[i])):
        if x == matriz[i][k]:
            print(i,k)



matriz = [
    [2,4,6],
    [1,3,5],
    [7,8,9]
]

x,y = map(int,input().split())

for i in range(len(matriz[x])):
    pass


matriz = [
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 15, 25, 35]
]
x = int(input())

for i in range(len(matriz)):
    print(matriz[i][x])



matriz = [
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 15, 25, 35]
]

dados = input().split()
x = int(dados[1])

if dados[0] == "L":
    for i in range(len(matriz[x])):
        print(matriz[x][i])

elif dados[0] == "C":
    for i in range(len(matriz)):
        print(matriz[i][x])

matriz = [
    [2,4,6],
    [1,3,5],
    [7,8,9]
]

dados = input().split()
x = int(dados[1])

if dados[0] == "l":
    for i in range(matriz[x]):
        pass


matriz = [
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 15, 25, 35],
    [12, 14, 16, 18]
]

x, y = map(int, input().split())

print(matriz[x][y])

if y < x:
    print("Harry")
else:
    print("Ron")

matriz = [
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 15, 25, 35],
    [12, 14, 16, 18]
]
somaXH = 0
somaYR = 0
x,y = map(int,input().split())

for i in range(len(matriz[x])):
        somaXH +=  matriz[x][i]

for i in range(len(matriz)):
    somaYR +=matriz[i][y]


if x > y : 
      print(f"Harry {somaXH}")
      print(f"Ron {somaYR-matriz[x][y]}")

else:
      print(f"Harry {somaXH-matriz[x][y]}")
      print(f"Ron {somaYR}")

estoque = [
    [1200, 3500, 3480],
    [3226, 6475, 2280],
    [2118, 1596, 3648]
]

custos = [150.00, 320.00, 490.00]

#soma = 0
#for i in range(len(estoque)):
   
#    soma+=estoque[i][0]
    

#print(soma)


#for i in range(len(estoque[0])):
 #       print(estoque[i][2])

for i in range(len(estoque[0])):
    soma = 0
    for k in range(len(estoque)):
        soma += estoque[k][i]
    print(soma)

matriz = [
    [2,4,6],
    [1,3,5],
    [7,8,9]
]


for i in range(len(matriz[0])):
    soma = 0
    for k in range(len(matriz)):
        soma += matriz[k][i]

    print(soma)



matriz = [
    [1, 0, 1, 1],
    [1, 0, 0, 1],
    [0, 1, 0, 1]
]
#PERCORRER UMA LINHA , SEUS VIZINHOS
x = int(input())

for i in range(len(matriz[x])-1):
    print(matriz[x][i],matriz[x][i+1])


#Seu exercício
#Leia um inteiro x, representando o índice de
# uma linha. Percorra essa linha e, 
# caso encontre dois zeros consecutivos, imprima os índices das duas colunas, e não seus valores.
x = int(input())

for i in range(len(matriz[x])-1):
    if matriz[x][i]==0 and matriz[x][i+1]==0  :
        print(i,i+1)

#Seu desafio
#Percorra toda a matriz e, ao encontrar dois zeros consecutivos na mesma linha, imprima:
# O índice da linha.
# O índice da primeira coluna.
# O índice da segunda coluna.

for i in range(len(matriz)):
    for k in range(len(matriz[i]) - 1):
        if matriz[i][k] == 0 and matriz[i][k+1] == 0:
            print(i, k, k+1)

#Quando conhecíamos a linha:
for k in range(len(matriz[x])-1):
    pass

#Quando precisamos descobrir a linha:
for i in range(len(matriz)):
    for k in range(len(matriz[i])-1):
        pass







n,m = map(int,input().split())

matriz = []

for i in range(n):
    a = list(map(int,input().split()))
    matriz.append(a)


print(matriz[x-1][y])
print(matriz[x+1][y])
print(matriz[x][y-1])
print(matriz[x][y+1])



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

matriz = [
    [5,  2,  4, 5],
    [0,  1,  8, 2],
    [17, 6,  5, 5],
    [0, 11,  7, 3]
]

for i in range(1,len(matriz)-1):
    for k in range(1,len(matriz[i])-1):
        print(i,k,matriz[i][k])

# DRIVE MATRIZ
#prep 8 e 9
matriz = [
    [1, 0, 1],
    [1, 1, 1],
    [0, 1, 0],
    [1, 1, 1],
    [0, 0, 1]
]

list_soma =[]
for i in range(len(matriz)):
    soma = 0
    for k in range(len(matriz[i])):
        if matriz[i][k]==1:
            soma+=1
    list_soma.append(soma)
    

maior = list_soma[0]
for i in list_soma:
    if i > maior:
        maior = i

print(maior)

#msm matriz

matriz = [
    [1, 0, 1],
    [1, 1, 1],
    [0, 1, 0],
    [1, 1, 1],
    [0, 0, 1]
]

list_soma =[]
for i in range(len(matriz)):
    soma = 0
    for k in range(len(matriz[i])):
        if matriz[i][k]==1:
            soma+=1
    list_soma.append(soma)
    

maior = list_soma[0]

for i in list_soma:
    if i > maior:
        maior = i

for i in range(len(list_soma)):
    if list_soma[i] == maior:
        print(i+1)

######## msm m
lista = []

for i in range(len(matriz[0])): #representaçao cpluna
    soma = 0
    for k in range(len(matriz)): #rep linhas
        soma += matriz[k][i]

    lista.append(soma)

print(lista)
########

""" 
Questão 8 — Bolão de futebol
Um jogador resolveu participar de um bolão de futebol. Para cada partida, ele pode marcar até três possibilidades de resultado:
- Coluna 1 — Vitória do time da casa.
- Coluna 2 — Empate.
- Coluna 3 — Vitória do time visitante.
O jogador pode marcar uma, duas ou até três possibilidades por partida.

Sua tarefa é desenvolver um programa que determine qual partida recebeu a maior quantidade de marcações. Caso haja empate, todas as partidas empatadas deverão ser informadas.
Entrada
A primeira linha contém um inteiro N, representando a quantidade de partidas.

As próximas N linhas contêm três inteiros, em que:
- 1 representa uma opção marcada.
- 0 representa uma opção não marcada.
Saída
Imprima o número de cada partida que recebeu a maior quantidade de marcações, em ordem crescente, uma por linha. As partidas são numeradas a partir de 1.
Exemplo de entrada
5
1 0 1
1 1 1
0 1 0
1 1 1
0 0 1

Exemplo de saída
2
4




Questão 9 — A preferência do apostador
Após analisar as apostas realizadas, o organizador do bolão deseja descobrir qual possibilidade de resultado foi mais escolhida pelo jogador, considerando todas as partidas.

Sua tarefa é desenvolver um programa que determine qual coluna recebeu a maior quantidade de marcações.
Entrada
A primeira linha contém um inteiro N, representando a quantidade de partidas.

As próximas N linhas contêm três inteiros, seguindo as mesmas regras da questão anterior.
Saída
Imprima o número da coluna que recebeu a maior quantidade de marcações.

Para esta adaptação, considere que existe uma única coluna vencedora, pois o professor não especificou como tratar empates na questão 9.
Exemplo de entrada
5
1 0 1
1 1 1
0 1 0
1 1 1
0 0 1

Exemplo de saída
3


Explicação
Partid	Casa	Empate	Visitante	

 1		1         0	        1	     
 2		1	      1         1        
 3		0	      1         0        
 4		1	      1         1        
 5		0	      0         1      	 

Total:  3         3         4
 

"""
#8
n = int(input())

matriz = []

for i in range(n):
    a = list(map(int, input().split()))
    matriz.append(a)

list_soma = []

for i in range(len(matriz)):
    soma = 0
    for k in range(len(matriz[i])):
        soma += matriz[i][k]
    list_soma.append(soma)

maior = list_soma[0]

for i in list_soma:
    if i > maior:
        maior = i

for i in range(len(list_soma)):
    if list_soma[i] == maior:
        print(i + 1)

#9
n = int(input())

matriz = []

for i in range(n):
    a = list(map(int, input().split()))
    matriz.append(a)

lista = []

for i in range(len(matriz[0])):
    soma = 0
    for k in range(len(matriz)):
        soma += matriz[k][i]
    lista.append(soma)

posicao = 0

for i in range(1, len(lista)):
    if lista[i] > lista[posicao]:
        posicao = i

print(posicao + 1)

