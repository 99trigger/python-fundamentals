lista = list(map(int,input().split()))

iguais = []

for i in range(len(lista)):
    for k in range(i + 1,len(lista)):
        if lista[i] == lista[k]:
            if lista[i] not in iguais:
                iguais.append(lista[i])
            break

for i in iguais: # ou print(*repetidos)
    print(i)