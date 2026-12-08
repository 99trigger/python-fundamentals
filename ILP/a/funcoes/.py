
#TERMINAR

n= int(input()) #obstaculos

a = list(map(int,input().split())) #altura obstaculo

s = int(input())#altura maxima do salto do explorador 

consegue = 0

for i in range(n):
    if a[i]<= s:
        
        consegue +=1
        print(a[i], consegue)

