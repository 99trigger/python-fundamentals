#a = input()

#print(a[1:-1])




palavra = input().lower()

vogais = ["a","e","i","o","u"]


qnr_v = 0

for i in range(len(palavra)):
    if palavra[i] in vogais:
        print(palavra[i])



palavra = input().lower()

vogais = ["a","e","i","o","u"]

contador = 0

for i in palavra:
    if i in vogais:
        contador +=1

print(contador)




meses= [
    "janeiro",
    "fevereiro",
    "marco",
    "abril",
    "maio",
    "junho",
    "julho",
    "agosto",
    "setembro",
    "outubro",
    "novembro",
    "dezembro",
]