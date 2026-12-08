data = input().split("/")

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

dia = int(data[0])

mes = meses[int(data[1])-1]

ano =data[2]

print(f"{dia} de {mes} de {ano}")