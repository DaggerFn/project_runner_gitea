import unittest
from app import calcular_soma

class TesteMatematica(unittest.TestCase):
    def test_soma_correta(self):
        # O teste verifica se 10 + 10 é igual a 20
        # Se for, passa. Se não for, falha o pipeline.
        self.assertEqual(calcular_soma(10, 10), 20)

if __name__ == '__main__':
    unittest.main()