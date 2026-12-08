n = int(input())

nmrs = list(map(int, input().split()))

c = int(input())

for i in range(n):
    if nmrs[i] == c:
        print(c)
        break
else:
    print("-1")

#############
#eu

n = int(input())

nmrs = list(map(int, input().split()))

c = int(input())

igual = False

for i in range(n):
    if nmrs[i] == c:
        igual =True

if igual:
    print(c)

else:
    print("-1")
#######
#chat 

n = int(input())
nmrs = list(map(int, input().split()))
c = int(input())

if c in nmrs:
    print(c)
else:
    print(-1)