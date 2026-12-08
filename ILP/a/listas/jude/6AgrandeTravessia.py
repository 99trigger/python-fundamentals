s, n = map(int, input().split())

pedras = [0] * n

for i in range(s):
    p = int(input())

    for j in range(0, n, p):
        pedras[j] = 1

for i in range(n):
    if i == n - 1:
        print(pedras[i])
    else:
        print(pedras[i], end=" ")