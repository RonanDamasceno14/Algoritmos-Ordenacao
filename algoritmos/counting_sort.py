# Counting Sort

def counting_sort(arr):
    if not arr: return []

    max_val = max(arr)
    min_val = min(arr)

    range_of_elements = max_val - min_val + 1

    count = [0] * range_of_elements
    output = [0] * len(arr)

    for num in arr:
        count[num - min_val] += 1

    for i in range(1, len(count)):
        count[i] += count[i - 1]

    for i in range(len(arr) - 1, -1, -1):
        output[count[arr[i] - min_val] - 1] = arr[i]
        count[arr[i] - min_val] -= 1

    for i in range(len(arr)):
        arr[i] = output[i]

    return arr

# Vantagens:
# Muito rápido para números específicos (O(N+K)). Estável.

# Desvantagens:
# Só funciona com inteiros. Ineficiente para números muito grandes.
