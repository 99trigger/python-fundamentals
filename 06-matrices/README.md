# Matrizes · Maior contagem de uns

Dada uma matriz de zeros e uns com pelo menos uma linha, determine quantos uns há na linha com mais uns. Se houver empate, o valor máximo continua o mesmo.

## Acompanhando o exemplo

| Índice da linha | Valores | Quantidade de uns |
| ---: | --- | ---: |
| 0 | `[1, 0, 1]` | 2 |
| 1 | `[1, 1, 1]` | 3 |
| 2 | `[0, 1, 0]` | 1 |
| 3 | `[1, 1, 1]` | 3 |
| 4 | `[0, 0, 1]` | 1 |

A [primeira solução](maior_contagem.py) guarda as contagens em `[2, 3, 1, 3, 1]` e depois percorre essa lista para encontrar o maior valor. A saída é `3`.

## Próxima tentativa

Calcule o mesmo resultado sem criar a lista `contagens` e sem usar `max()`. Mantenha o nome da função e o retorno para poder repetir os [cinco testes](test_maior_contagem.py).

Antes de editar, pense em qual momento do laço o total de uma linha já está completo.

```bash
python 06-matrices/maior_contagem.py
python -m unittest discover -s 06-matrices -v
```

Depois da alteração, use `git diff` para comparar as duas versões e explique qual informação deixou de ser armazenada.
