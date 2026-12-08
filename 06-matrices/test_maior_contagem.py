import unittest

from maior_contagem import maior_contagem


class TestMaiorContagem(unittest.TestCase):
    def test_duas_linhas_empatadas(self):
        matriz = [
            [1, 0, 1],
            [1, 1, 1],
            [0, 1, 0],
            [1, 1, 1],
            [0, 0, 1],
        ]
        self.assertEqual(maior_contagem(matriz), 3)

    def test_apenas_zeros(self):
        self.assertEqual(maior_contagem([[0, 0], [0, 0]]), 0)

    def test_uma_linha(self):
        self.assertEqual(maior_contagem([[1, 0, 0, 1]]), 2)

    def test_uma_coluna(self):
        self.assertEqual(maior_contagem([[1], [1], [1]]), 1)

    def test_maior_na_ultima_linha(self):
        matriz = [[1, 0, 0], [0, 0, 0], [0, 1, 1]]
        self.assertEqual(maior_contagem(matriz), 2)
