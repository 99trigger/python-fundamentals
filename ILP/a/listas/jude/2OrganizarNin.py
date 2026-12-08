n = int(input())

lista = list(map(int,input().split()))

for i in range(len(lista),0,-1):
    print(f"{i}: {lista[i-1]}")

#print(len(lista)) ==n . Nesse caso 5
      
# ou pelo chat
nmrs = list(map(int, input().split()))
for i in range(n, 0, -1):
    print(f"{i}: {nmrs[i-1]}")