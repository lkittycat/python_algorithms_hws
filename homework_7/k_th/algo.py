import heapq


def find_kth_largest(nums, k):
    """Вернуть k-й по величине элемент, не изменяя nums."""
    if not 1 <= k <= len(nums):
        raise ValueError("k должно быть от 1 до длины массива")
    heap = []
    for value in nums:
        if len(heap) < k:
            heap.append(value)
            child = len(heap) - 1
            while child > 0:
                parent = (child - 1) // 2
                if heap[parent] <= heap[child]:
                    break
                heap[parent], heap[child] = heap[child], heap[parent]
                child = parent
        elif value > heap[0]:
            heap[0] = value
            parent = 0
            while 2 * parent + 1 < k:
                child = 2 * parent + 1
                if child + 1 < k and heap[child + 1] < heap[child]:
                    child += 1
                if heap[parent] <= heap[child]:
                    break
                heap[parent], heap[child] = heap[child], heap[parent]
                parent = child
    return heap[0]


def find_kth_largest_heapq(nums, k):
    """Та же задача с minheap из heapq."""
    if not 1 <= k <= len(nums):
        raise ValueError("k должно быть от 1 до длины массива")
    heap = []
    for value in nums:
        if len(heap) < k:
            heapq.heappush(heap, value)
        elif value > heap[0]:
            heapq.heapreplace(heap, value)
    return heap[0]
