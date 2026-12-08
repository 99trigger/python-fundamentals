"""Encontra a maior quantidade de uns em uma linha da matriz."""


def maior_contagem(matriz):
    """Recebe uma matriz de zeros e uns com pelo menos uma linha."""
    contagens = []

    for i in range(len(matriz)):
        soma = 0
        for k in range(len(matriz[i])):
            if matriz[i][k] == 1:
                soma += 1
        contagens.append(soma)

    maior = contagens[0]
    for quantidade in contagens:
        if quantidade > maior:
            maior = quantidade

    return maior


if __name__ == "__main__":
    exemplo = [
        [1, 0, 1],
        [1, 1, 1],
        [0, 1, 0],
        [1, 1, 1],
        [0, 0, 1],
    ]
    print(maior_contagem(exemplo))
