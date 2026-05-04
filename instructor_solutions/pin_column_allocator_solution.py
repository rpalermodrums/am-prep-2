import heapq


def allocate_pins(k: int, posts: list[int]) -> list[int]:
    if k <= 0:
        raise ValueError("k must be positive")

    heap = [(0, column) for column in range(k)]
    heapq.heapify(heap)

    assignments = []
    for height in posts:
        current_height, column = heapq.heappop(heap)
        assignments.append(column)
        heapq.heappush(heap, (current_height + height, column))

    return assignments
