qnt_fases = int(input())

fases = list(map(int,input().split()))

life = int(input())
container_life = life

dano = 0

for i in range(qnt_fases):
    if fases[i] == 1:
        dano = 0

    elif fases[i]>=2:
        dano += fases[i]
        if dano >= life:
            print("You Died")
            break
else:
    print("Yes, you can")



# 0  = livre
# 1 = com altares de prie dieu
# 2 <= X <= 1000, = chefes(valor inteiro é o dano)
# 
# 
# #ou chat


n = int(input())
fases = list(map(int, input().split()))

vida_maxima = int(input())
vida_atual = vida_maxima

for i in fases:
    if i == 1:
        vida_atual = vida_maxima

    elif i >= 2:
        vida_atual -= i

        if vida_atual <= 0:
            print("You Died")
            break
else:
    print("Yes, you can")