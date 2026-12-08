n= int(input())

pesos = 0

for i in range(n):
    dados = input().split()
    k = int(dados[1])
    pesos +=k

c = int(input())

if pesos >c:
    print("Vamos virar almoço de aranhas gigantes!")
else:
    print("Vamos todos encontrar a montanha!")

#variaçao
nome, k = input().split()
pesos += int(k)