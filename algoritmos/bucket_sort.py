# Bucket Sort

def insertion_sort_for_bucket(b):
    for i in range(1, len(b)):
        up = b[i]
        j = i - 1
        while j >= 0 and b[j] > up:
            b[j + 1] = b[j]
            j -= 1
        b[j + 1] = up
    return b

def bucket_sort(arr):
    n = len(arr)
    if n == 0: return []

    num_buckets = 10
    buckets = [[] for _ in range(num_buckets)]

    max_val = max(arr)
    min_val = min(arr)

    if max_val == min_val: return arr

    bucket_range = (max_val - min_val + 1) / num_buckets

    for num in arr:
        bucket_idx = int((num - min_val) / bucket_range)
        if bucket_idx >= num_buckets:
             bucket_idx = num_buckets - 1
        buckets[bucket_idx].append(num)

    for i in range(num_buckets):
        insertion_sort_for_bucket(buckets[i])

    k = 0
    for i in range(num_buckets):
        for val in buckets[i]:
            arr[k] = val
            k += 1

    return arr

# Vantagens:
# Muito rápido (O(N+K)) para dados uniformes. Estável.

# Desvantagens:
# Lento se dados não são uniformes. Usa memória extra.
