n = int(input())

equipe = []
for i in range(n):
    x = int(input())
    equipe.append(x)

if 1 in equipe and 2 in equipe:
    print("Equipe Balanceada")

else:
    print("Equipe desbalanceada")