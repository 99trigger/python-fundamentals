
lst = list(map(int, input().split()))

for i in range(len(lst)):
    for j in range(lst[i]):
        print(j, end=" ")
    print()






    lst = [3, 1, 4]

for i in range(len(lst)):
    for j in range(lst[i]):
        if j % 2 == 0:
            print(i, j)



n = int(input())

lst = []


for i in range(n):
    if i % 2 == 0:
        a= 1
        lst.append(a)
    else:
        b=0
        lst.append(b)
       

print(lst)


n = int(input())

n_zrs = n*[0]



for i in range(n):
    if i % 2 == 0:
        n_zrs[i]=1
        
print(n_zrs)



dados = input().split()

for i in range(int(dados[0])):
    p = int(input())
    for j in range(int(dados[1])):
        if p %2 ==0:
            print(1, end=" ")
        else:
            print(0, end=" ")