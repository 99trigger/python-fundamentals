"""Testa o programa com a mesma entrada de texto que ele recebe no terminal."""

import subprocess
import sys
import unittest
from pathlib import Path


PROGRAMA = Path(__file__).with_name("maior_de_100.py")


def executar(valores):
    entrada = "".join(f"{valor}\n" for valor in valores)
    resultado = subprocess.run(
        [sys.executable, str(PROGRAMA)],
        input=entrada,
        capture_output=True,
        text=True,
        check=True,
        timeout=5,
    )
    return resultado.stdout.splitlines()


class TestMaiorDe100(unittest.TestCase):
    def test_maior_no_final(self):
        self.assertEqual(executar(range(1, 101)), ["100", "100"])

    def test_maior_no_inicio(self):
        self.assertEqual(executar(range(100, 0, -1)), ["100", "1"])

    def test_empate_preserva_primeira_posicao(self):
        self.assertEqual(executar([7] * 100), ["7", "1"])
