# Fundamentos de Python

Exercícios de lógica e programação em Python, com exemplos de entrada e saída, testes e revisões das soluções. Alguns desafios usam situações de um restaurante, como o cálculo de frete e a busca de uma comanda.

## Exercícios por assunto

| Assunto | Exercício | Material |
| --- | --- | --- |
| [01 · Condicionais](01-conditionals/) | Frete do pedido | Desafio |
| [02 · Laços](02-loops/) | Maior de 100 | [Solução](02-loops/maior_de_100.py) · [Testes](02-loops/test_maior_de_100.py) |
| [03 · Listas](03-lists/) | Quedas no tempo de preparo | Desafio |
| [04 · Funções](04-functions/) | Subtotal de um item | Desafio |
| [05 · Strings](05-strings/) | Observações da cozinha | Desafio |
| [06 · Matrizes](06-matrices/) | Maior contagem de uns por linha | [Solução](06-matrices/maior_contagem.py) · [Testes](06-matrices/test_maior_contagem.py) |
| [07 · Algoritmos](07-algorithms/) | Busca de uma comanda | Desafio |

## Executar

Use Python 3.8 ou superior. Todos os exercícios usam apenas a biblioteca padrão. Na raiz do repositório, execute o exemplo de matrizes. A saída esperada é `3`.

```bash
python 06-matrices/maior_contagem.py
```

Para conferir as duas soluções, execute os testes de cada pasta.

```bash
python -m unittest discover -s 02-loops -v
python -m unittest discover -s 06-matrices -v
```

No Windows, se o comando `python` não estiver disponível, experimente `py`.

## Revisar uma solução com Git

A [próxima prática de matrizes](06-matrices/#próxima-tentativa) é calcular o maior valor sem guardar todas as contagens. Antes de editar, rode os testes. Quando terminar, repita os testes e confira as alterações.

```bash
git status
git diff
git add 06-matrices/maior_contagem.py
git diff --staged
```

Se a alteração estiver correta, registre o que mudou. Com o repositório já conectado ao GitHub, use `git push` para enviar o commit.

```bash
git commit -m "Calcula a maior contagem sem guardar os totais de todas as linhas"
git push
```
