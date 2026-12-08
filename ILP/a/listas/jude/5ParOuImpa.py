n = int(input())
nmrs = list(map(int,input().split()))

pars = []
imps = []

for i in nmrs:
    if i %2==0:
        pars.append(i)

    elif i %2!=0:
        imps.append(i)

if len(pars) > 0:
    print(*pars)

if len(imps) > 0:
    print(*imps)

############################3
#chat

n = int(input())
nmrs = list(map(int,input().split()))

pars = []
imps = []

for i in nmrs:
    if i %2==0:
        pars.append(i)
    else:
        imps.append(i)
print(*pars)
print(*imps)