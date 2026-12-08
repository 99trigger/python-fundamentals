n = int(input())

matriz = []
acm_darmom = 0
acm_caghas = 0

for i in range(n):
    s = list(map(int,input().split())) #soldados dos exercitos
    matriz.append(s)

d,c = map(int,input().split())
#exercito darmon  / exercito craghasDrahar

for i in range(len(matriz)):
    for k in range(len(matriz[i])):
        if matriz[i][k] == d:
            acm_darmom += 1

        if matriz[i][k] == c:
            acm_caghas += 1

if acm_darmom > acm_caghas:
    print("Continuar patrulhando!")
#"Continuar patrulhando!"

else:
    print("Dracarys!")

#"Dracarys!"