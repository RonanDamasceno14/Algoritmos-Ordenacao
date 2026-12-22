import random
import unittest
from dataclasses import dataclass

from algoritmos.bubble_sort import bubble_sort
from algoritmos.bucket_sort import bucket_sort
from algoritmos.counting_sort import counting_sort
from algoritmos.heap_sort import heap_sort
from algoritmos.insertion_sort import insertion_sort
from algoritmos.merge_sort import merge_sort
from algoritmos.quick_sort import quick_sort
from algoritmos.radix_sort import radix_sort
from algoritmos.selection_sort import selection_sort


ALGORITMOS = (
    selection_sort, bubble_sort, insertion_sort, merge_sort, quick_sort,
    heap_sort, counting_sort, radix_sort, bucket_sort,
)


@dataclass
class Registro:
    chave: int
    identificador: str

    def __lt__(self, outro):
        return self.chave < outro.chave


class TestOrdenacao(unittest.TestCase):
    def test_listas_nao_negativas(self):
        casos = ([], [0], [0, 1, 2, 3], [9, 5, 2, 0], [4, 4, 1, 1, 0])
        for algoritmo in ALGORITMOS:
            for valores in casos:
                with self.subTest(algoritmo=algoritmo.__name__, valores=valores):
                    self.assertEqual(algoritmo(valores.copy()), sorted(valores))

    def test_lista_pseudoaleatoria_reproduzivel(self):
        gerador = random.Random(42)
        valores = [gerador.randrange(100) for _ in range(50)]
        for algoritmo in ALGORITMOS:
            with self.subTest(algoritmo=algoritmo.__name__):
                self.assertEqual(algoritmo(valores.copy()), sorted(valores))

    def test_inteiros_negativos(self):
        valores = [3, -2, 0, -10, 5, -2]
        for algoritmo in ALGORITMOS:
            if algoritmo is radix_sort:
                continue
            with self.subTest(algoritmo=algoritmo.__name__):
                self.assertEqual(algoritmo(valores.copy()), sorted(valores))

    def test_merge_sort_preserva_ordem_dos_empates(self):
        registros = [Registro(2, "A"), Registro(1, "B"),
                     Registro(2, "C"), Registro(1, "D")]
        resultado = merge_sort(registros.copy())
        self.assertEqual([r.identificador for r in resultado], ["B", "D", "A", "C"])

    def test_radix_sort_rejeita_entrada_invalida_sem_altera_la(self):
        for valores in ([-5, -1], [3, -1, 2], [2, 1.5]):
            with self.subTest(valores=valores):
                entrada = valores.copy()
                with self.assertRaisesRegex(ValueError, "não negativos"):
                    radix_sort(entrada)
                self.assertEqual(entrada, valores)


if __name__ == "__main__":
    unittest.main()
