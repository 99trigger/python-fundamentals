matriz = [
    [2,4,6],
    [1,3,5],
    [7,8,9]
]

for i in range(len(matriz[0])):
    soma = 0
    for k in range(len(matriz)):
        soma+= matriz[k][i]
    print(soma)

"""
| Ordem | Questão | Origem |
|---|---|---|
| 1 | Questão 8 | Drive |
| 2 | Questão 9 | Drive |
| 3 | Stardew Valley | JUDE |
| 4 | A estante de livros de Robertin | JUDE atual |
| 5 | Questão 2 | Drive |
| 6 | Monitoramento das Bordas do Reservatório | JUDE atual |
| 7 | Espartano Covarde | JUDE atual |
| 8 | Anticorpos do Covid-19 | JUDE atual |
| 9 | Oxi véi, cadê a praia? | JUDE |
| 10 | Dominó | Prova antiga |
| 11 | Questão 1 | Drive |
| 12 | Questão 3 | Drive |
"""