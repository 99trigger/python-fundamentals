# Laços · Maior de 100

O [programa](maior_de_100.py) lê 100 inteiros positivos, um por linha. Ele imprime o maior valor e, na linha seguinte, sua primeira posição, contando a partir de 1.

O laço guarda só o maior valor visto até o momento e sua posição. Se o mesmo valor aparece outra vez, a comparação estrita `>` preserva a posição anterior.

| Entrada | Maior | Posição |
| --- | ---: | ---: |
| De 1 até 100 | 100 | 100 |
| De 100 até 1 | 100 | 1 |
| Cem vezes o número 7 | 7 | 1 |

## Executar no PowerShell

Na raiz do repositório, gere os números de 1 a 100 e envie-os ao programa.

```powershell
1..100 | python 02-loops/maior_de_100.py
```

Para conferir os três casos, execute `python -m unittest discover -s 02-loops -v`.

## Para investigar

Por que inicializar `maior` com zero funciona aqui? O que precisaria mudar se todos os valores pudessem ser negativos?
