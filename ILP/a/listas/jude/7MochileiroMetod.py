n = int(input())

lst= list(map(int, input().split()))

for i in range(n-1,-1,-1):
    print(lst[i], end=" ")

#########
#sem risco

n = int(input())
lst = list(map(int, input().split()))

for i in range(n-1, -1, -1):
    if i == 0:
        print(lst[i])
    else:
        print(lst[i], end=" ")