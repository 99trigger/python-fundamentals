n , m = map(int, input().split())

l = list(map(int, input().split()))

nv = [] #nova lista sem 0 (pode ser = validas )

for i in range(len(l)):
    if l[i] != 0 :
        nv.append(l[i])

print(*nv[-m:])