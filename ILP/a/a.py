lst = [1,5,3,4]

maior = lst[0]

for i in range(len(lst)):
    if lst[i] > maior:
        maior = lst[i]

print(maior)