"""Lê 100 inteiros positivos e imprime o maior e sua primeira posição."""

maior = 0

for i in range(1, 101):
    x = int(input())
    if x > maior:
        maior = x
        posicao = i

print(maior)
print(posicao)