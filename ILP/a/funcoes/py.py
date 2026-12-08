n = int(input())
lst = list(map(int, input().split()))
s = int(input())

contador = 0

for i in range(n):
    if lst[i] <= s:
        contador += 1
    else:
        break

print(contador)

if contador == n:
    print(1)
else:
    print(0)