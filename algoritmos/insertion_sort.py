# Insertion Sort (ordenação por inserção)

def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        chave = arr[i]
        j = i - 1
        while j >= 0 and chave < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = chave
    return arr

# Vantagens:
# Simples. Bom para poucos itens ou quase ordenados. Estável.

# Desvantagens:
# Lento (O(N^2)) para muitos itens.
