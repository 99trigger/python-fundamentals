p = int(input())
t = 1

alarme = False

while t!=0:
    t= int(input())

    if t > p:
        alarme = True


if alarme:
    print("ALARME")

else:
    print("O Havai pode dormir tranquilo")

