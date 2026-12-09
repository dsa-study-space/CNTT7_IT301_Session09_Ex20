"""Nghiên cứu mở rộng: so sánh heapq và list + bisect.insort cho hàng đợi ưu tiên."""

import bisect
import heapq
import platform
import random
import timeit


def sort_with_heapq(tickets):
    """Sắp xếp n phiếu theo (-priority, seq, code) bằng heapq."""
    heap = []
    for seq, (code, priority) in enumerate(tickets):
        heapq.heappush(heap, (-priority, seq, code))
    result = []
    while heap:
        _, _, code = heapq.heappop(heap)
        result.append(code)
    return result


def sort_with_insort(tickets):
    """Sắp xếp n phiếu theo (-priority, seq, code) bằng list + bisect.insort."""
    ordered = []
    for seq, (code, priority) in enumerate(tickets):
        bisect.insort(ordered, (-priority, seq, code))
    return [code for _, _, code in ordered]


if __name__ == "__main__":
    print("Python:", platform.python_version(), platform.machine(), platform.processor())

    rng = random.Random(42)
    sample = [(f"TK{i}", rng.randint(1, 5)) for i in range(500)]
    assert sort_with_heapq(sample) == sort_with_insort(sample), "Hai cách cho kết quả khác nhau!"
    print("Kiểm tra khớp kết quả: OK")

    for n in [25000, 50000, 100000]:
        data = [(f"TK{i}", rng.randint(1, 5)) for i in range(n)]
        t_heap = timeit.timeit(lambda: sort_with_heapq(data), number=1)
        t_insort = timeit.timeit(lambda: sort_with_insort(data), number=1)
        print(f"n={n}: heapq={t_heap:.6f}s, insort={t_insort:.6f}s")
