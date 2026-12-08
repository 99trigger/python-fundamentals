def dobro(numero):
    return numero * 2

resultado = dobro(5)
print(resultado)

#Aqui, numero é um parâmetro, 5 é o argumento,
# return devolve o resultado e encerra a função, 
# enquanto print() exibe o valor.


def maior_de_dois(a, b):
    if a >= b:
        return a
    return b

n1, n2 = map(int, input().split())
resultado = maior_de_dois(n1, n2)

print(resultado) 


#ver


def contar_pares(numeros):
    qtd = 0

    for i in numeros:
        if i % 2 == 0:
            qtd += 1

        return qtd


lista = [2, 5, 8, 11, 14]

resultado = contar_pares(lista)
print(resultado)






###############







def conversao(a, b):
    if a > 12:
        a = a - 12
        return a, b, "P"

    elif a == 12:
        return a, b, "P"

    elif a == 0:
        a = a + 12
        return a, b, "A"

    else:
        return a, b, "A"


def exibir(hora, minuto, periodo):
    print(f"{hora}:{minuto:02d} {periodo}.M.")


a, b = map(int, input().split())

hora, minuto, periodo = conversao(a, b)

exibir(hora, minuto, periodo)


while True:
    a, b = map(int, input().split())

    hora, minuto, periodo = conversao(a, b)
    exibir(hora, minuto, periodo)

    continuar = input("Deseja continuar? (S/N): ")

    if continuar.upper() != "S":
        break




#vc

def conversao(a,b):
   if a > 12:
      a= a - 12
      return f"{a}:{b:02d} P.M."

   elif a == 12:
      return f"{a}:{b:02d} P.M."
   
   elif a == 0:
      a = a + 12
      return f"{a}:{b:02d} A.M."

   else:
      return f"{a}:{b:02d} A.M."



a,b = (map(int,input().split()))


print(conversao(a,b))






#######
def chop(t):
    t.pop()
    t.pop(0)
    return

lista = [10, 20, 30, 40, 50]

chop(lista)
print(lista)




#########
def is_sorted(t):
    for i in range(len(t)):
        if t[i] == t[i+1] or t[i] < t[i+1]:
            return True
        return False
        
lst= list(map(int,input().split()))

print(is_sorted(lst))

#sem func
lst= list(map(int,input().split()))

condicao = False

for i in range(len(lst)-1):

    if lst[i] > lst[i+1]:
        condicao = True
        if condicao:
            break
    else:
        print("de boa")    



