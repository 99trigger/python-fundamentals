numeros = [10, 20, 30]


#possivelmente str
numeros = input().split()

#Ler os valores e convertê-los em inteiros? lista nao?
numeros = list(map(int, input().split()))


#revsiao intensiva

numeros = [6, 3, 9, 2, 7]

for i in range(len(numeros) - 1):
    if numeros[i] > numeros[i + 1]:
        print(i, numeros[i + 1])

# Quantas voltas o for executa? 4
# . Quais valores i assume? 0123
#O que será impresso? Escreva a saída exata 0 3 n/ 2 2
#Por que utilizamos len(numeros) - 1 e não len(numeros)?porque haveria comparação fora do range e daria erro 


numeros = [3, 5, 7, 9]

for i in numeros:
    if i == 7:
        print("Achei")
        break   # ao retiraro break
    else:
        print("Diferente")
else:
    print("Fim")

print("Terminou")

#else do if: executa quando a condição do if é falsa.

#else do for: executa quando o laço termina sem ser interrompido por break.

numeros = [2, 4, 6]

for i in numeros:
    if i == 9:
        print("Achei")
        break
else:
    print("Nao achei")

print("Fim")

#Escreva um programa que receba uma lista de números inteiros e encontre a posição do primeiro número negativo.

#Se não existir nenhum número negativo, imprima -1.

nmrs = list(map(int, input().split()))

for i in range(len(nmrs)):
    if nmrs[i] < 0:
        print(i)
        break

else:
    print("-1")
#Nesse caso, usamos len(nmrs)-1 para impedir que i+1 acesse uma posição inexistente.
#------------

#criacao de listas 

numeros = []

numeros.append(5)
numeros.append(8)
numeros.append(12)

print(numeros)

#######
numeros = [3, 6, 9, 12]
resultado = []

for i in numeros:
    if i > 5:
        resultado.append(i)

print(resultado)

#Escreva um programa que:
#- Leia uma lista de números inteiros em uma única linha.
#- Crie outra lista contendo somente os números pares.
#- Imprima a nova lista.


a_lst = []
lst = list(map(int, input().split()))

for i in lst:
    if i % 2 == 0 :
        a_lst.append(i)

print(a_lst)    
##############
#conceitos para  Qust2 jude:
#range(inicio, fim, passo)

#-----------
for i in range(0, 10, 2):
    print(i)
0
2
4
6
8
#O passo é 2, então avançamos de dois em dois.
#---------

for i in range(5,0,-1):
    print(i)
5
4
3
2
1

#Perceba que o 0 não aparece, porque o limite final
#não é incluído.

#Agora temos uma distinção importante:
#- numeros[-1] acessa o último elemento da lista.
#- range(3, -1, -1) gera os índices 3, 2, 1, 0 para percorrermos a lista de trás para frente.


#EXERCICIO
#Quero que você escreva um programa que leia uma lista de inteiros
# e imprima seus elementos de trás para frente, um por linha.

lst = list(map(int, input().split()))

for i in range(len(lst) -1,-1,-1):
    print(lst[i])

# verificação

numeros = [4, 8, 12, 16]

for i in range(len(numeros)-1):
    print(numeros[i], numeros[i+1])


# 4 8
# 8 12
# 12 16
# 
# 
# 
 

 #VOLTANDO PARA APPEND
 #Exercício — Construindo uma nova lista
#Escreva um programa que:
#- Leia uma lista de números inteiros em uma única linha.
#- Crie uma segunda lista, inicialmente vazia.
#- Adicione à segunda lista apenas os números maiores que 10, mas multiplicados por 2.
#- Imprima a nova lista.

lst = map(int,input().split())

lst_vz = []

for i in lst:
    if i > 10:
        a = i*2
        lst_vz.append(a)

print(lst_vz)


#############
numeros = []

numeros.append(7)
numeros.append(12)
numeros[0] = 3

print(numeros)
#Qual será a saída?
#3 , 12

########
#exercício — Alterando posições
#Enunciado: leia uma lista de números inteiros. Substitua todos os números
# negativos por 0, mantendo os demais valores. Imprima a lista modificada.

lst = list(map(int, input().split()))


for i in range(len(lst)):
    if lst[i] < 0:
        lst[i] = 0
       

print(lst)
#####################
#conceito:
#uma última ideia que será útil: criar uma lista com várias
# posições já preenchidas.
pedras = [0] * 5

print(pedras)
#saida:
[0, 0, 0, 0, 0]

#Agora podemos modificar posições específicas:
pedras[2] = 1
pedras[4] = 1

print(pedras)


#REFORMULACAO############


#LAÇO ANINHADO
for i in range(2):
    print("Fora")

    for j in range(3):
        print("Dentro")


for i in range(2):
    for j in range(3):
        print(i, j)
#0 0
#0 1
#0 2
#1 0
#1 1
#1 2


for i in range(3):
    for j in range(2):
        print(i, j)

#0 0
#0 1
#1 0
#1 1
#2 0
#2 1

###############
i = 3

for j in range(i):
    print("Olá")

i = 3

for j in range(i):
    print(i)

i = 3

for j in range(i):
    print(i, end=" ")
#deixa na linha hrz


for i in range(1,5):
    for j in range(i):
        print(i, end=" ")

    print()
#1 
#2 2 
#3 3 3 
#4 4 4 4 


for i in range(1, 5):
    for j in range(i):
        print(j + 1, end=" ")

    print()

#1
#1 2
#1 2 3
#1 2 3 4

print(i)      # Imprime o valor do laço externo
print(j)      # Imprime o valor do laço interno
print(j + 1)  # Imprime o valor do laço interno mais 1


#ex easy para entender
i = 4

for j in range(i):
    print(j + 1)





###
#exercici
#Leia um inteiro n e produza o seguinte padrão:
#ent
3
#saida
#1
#1 2
#1 2 3

n = int(input())

for i in range(1,n+1):
    for j in range(i):
        print(j+1, end=" ")
    print()
#########
#verificação 1
for i in range(2, 5):
    for j in range(1, 4):
        if i > j:
            print(i, j)




#Qual será a saída completa, na ordem exata?

2,1 
3,1 
3,2 
4,1
4,2
4,3

#Quantas vezes a condição i > j será avaliada?
9


#Quantas vezes o print() será executado?
6

#verificação 2
#Escreva um programa que leia um número 
#inteiro positivo n e imprima o seguinte padrão:
#4

#4 3 2 1
#3 2 1
#2 1
#1

n = int(input())

for i in range(n,0,-1):
    for j in range(i):
        print(i-j,end=" ")
    print()

####


lst = [2, 4]

lst[0]  # 2
lst[1]  # 4

#na segunda volta
i = 1# O i recebe 1.

#O Python consulta lst[i].
lst[1]  # 4

#O for interno utiliza esse valor.
for j in range(1, 4+1): #ou sejae(1, 5)
    print(j, end=" ")

#Então j recebe
#1 2 3 4

#teste feitoo:
n = int(input())

for i in range(1,n+1):
    print(i, end=" ")


#excalidraaaaw
v = [10,20,30,40,50]

m = 3 

print(*v[-m:])






#questoes do passado
#cs


lista = [4,10,7,6]

maior = lista[0]

for i in lista:
    if i > maior:
        maior = i

print(maior)

lista = [4, 10, 7, 6]

print(max(lista))  # Maior: 10
print(min(lista))  # Menor: 4
print(sum(lista))  # Soma: 27
print(len(lista))  # Quantidade: 4




n, t = map(int, input().split())

tempos = []
tempo_limitado = []
soma = 0

for i in range(n):
    h = int(input())
    tempos.append(h)

for i in range(len(tempos)):
    soma += tempos[i]

    if soma <= t:
        tempo_limitado.append(soma)
    else:
        break

print(len(tempo_limitado))