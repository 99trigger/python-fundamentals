while True:
    nome, sat = input().split()
    sat = int(sat)

    if nome == "#" and sat == 0:
        break

    if sat >= 90:
        print(f"{nome} Alta")
    else:
        print(f"{nome} Internar")