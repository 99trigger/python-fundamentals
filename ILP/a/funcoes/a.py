lst = [4, 7, 2, 4]

for i in range(len(lst)):
    for j in range(len(lst)):
       if lst[i] == lst[j] and i != j:
          print("Duplicado encontrado")




lst = list(map(int, input().split()))

a = False

for i in range(len(lst)):
    for j in range(len(lst)):
        if lst[i] == lst[j] and i != j:
            a = True
            break

print(a)

# eu pergunto porque eu nao preciso condinar antes... tipo nao consigo so printar
#true ou false como um return em uma funcao