def makeheap_n_log_n(arr):
    """Преобразовать arr в minheap на месте последовательными добавлениями."""
    for i in range(1, len(arr)):
        child = i
        while child > 0:
            parent = (child - 1) // 2
            if arr[parent] <= arr[child]:
                break
            arr[parent], arr[child] = arr[child], arr[parent]
            child = parent


def makeheap(arr):
    """Преобразовать arr в minheap на месте снизу вверх."""
    n = len(arr)
    for root in range(n // 2 - 1, -1, -1):
        parent = root
        while 2 * parent + 1 < n:
            child = 2 * parent + 1
            if child + 1 < n and arr[child + 1] < arr[child]:
                child += 1
            if arr[parent] <= arr[child]:
                break
            arr[parent], arr[child] = arr[child], arr[parent]
            parent = child
