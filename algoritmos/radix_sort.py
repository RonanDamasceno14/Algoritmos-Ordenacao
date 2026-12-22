# Radix Sort

def counting_sort_for_radix(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 10

    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1

    for i in range(n):
        arr[i] = output[i]

def radix_sort(arr):
    if any(not isinstance(num, int) or num < 0 for num in arr):
        raise ValueError("Radix Sort requer inteiros não negativos.")
    if not arr: return []

    max_val = max(arr)

    exp = 1
    while max_val // exp > 0:
        counting_sort_for_radix(arr, exp)
        exp *= 10

    return arr

# Vantagens:
# Rápido para inteiros (O(d*(N+K))). Estável.

# Desvantagens:
# Nesta implementação, só para inteiros não negativos. Complexo.
