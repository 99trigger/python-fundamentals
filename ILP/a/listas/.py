sort = [2,4,6,8,18]

maior = sort[0]

for i in sort:
    if i > maior:
        maior = i

print(maior)


sort = [2,4,6,4,8,18,6,3]
iguais =  []

for i in range(len(sort)):
    for k in range(i+1,len(sort)):
        if sort[i] == sort[k]:
            iguais.append(sort[i])
            
for i in iguais:
    print(i)












