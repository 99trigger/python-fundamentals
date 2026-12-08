n = int(input())
lista = list(map(int,input().split()))
c= int(input())

pontos = 0 

for i in lista:
    if i == c:
        pontos -= i
    else:
        pontos+= i
print(pontos)

