# Algoritmos de ordenação

Trabalho acadêmico voltado ao estudo de algoritmos de ordenação e lógica de programação.

O pacote [TRABALHO ALGORITIMOS.rar](TRABALHO%20ALGORITIMOS.rar) preserva integralmente os arquivos originais. A versão em [algoritmos/](algoritmos/) deixa as implementações acessíveis diretamente pelo GitHub, sem precisar extrair o RAR.

## Código e exemplos

| Algoritmo | Implementação |
|---|---|
| Selection Sort | [selection_sort.py](algoritmos/selection_sort.py) |
| Bubble Sort | [bubble_sort.py](algoritmos/bubble_sort.py) |
| Insertion Sort | [insertion_sort.py](algoritmos/insertion_sort.py) |
| Merge Sort | [merge_sort.py](algoritmos/merge_sort.py) |
| Quick Sort | [quick_sort.py](algoritmos/quick_sort.py) |
| Heap Sort | [heap_sort.py](algoritmos/heap_sort.py) |
| Counting Sort | [counting_sort.py](algoritmos/counting_sort.py) |
| Radix Sort | [radix_sort.py](algoritmos/radix_sort.py) |
| Bucket Sort | [bucket_sort.py](algoritmos/bucket_sort.py) |

Requisito: Python 3.10 ou superior, sem dependências externas. Na raiz do projeto:

```python
from algoritmos.merge_sort import merge_sort

valores = [5, 2, 3, 2]
print(merge_sort(valores.copy()))  # [2, 2, 3, 5]
```

As funções recebem listas e retornam o resultado ordenado. Algumas alteram a lista original; use `copy()` se quiser preservá-la. Counting Sort requer inteiros e usa memória proporcional à amplitude dos valores. Radix Sort, nesta versão, aceita apenas inteiros não negativos.

Na versão extraída, o Merge Sort preserva a ordem original dos elementos com chaves iguais, dando prioridade à metade esquerda nos empates. O Radix Sort rejeita entradas fora do domínio antes de modificar a lista. O RAR é mantido como registro histórico do trabalho.

## Testes

```bash
python -m unittest discover -s tests -v
```

Os testes comparam as nove implementações com `sorted()` em listas de inteiros, incluindo entradas vazias, valores repetidos e listas ordenadas, invertidas e pseudoaleatórias. Também verificam inteiros negativos nos algoritmos compatíveis, a estabilidade do Merge Sort e a rejeição de entradas inválidas pelo Radix Sort. São testes de corretude, não uma medição de desempenho.

[LinkedIn — Ronan Damasceno](https://www.linkedin.com/in/ronandamasceno14/)
