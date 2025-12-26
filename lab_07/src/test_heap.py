import unittest

from heap import Heap, MinHeap, MaxHeap
from heapsort import heapsort, heapsort_inplace
from priority_queue import PriorityQueue


class TestHeap(unittest.TestCase):
    def test_min_heap_insert_extract(self):
        h = MinHeap()
        data = [5, 1, 3, 2, 4]
        for x in data:
            h.insert(x)
        out = [h.extract() for _ in range(len(h))]
        self.assertEqual(out, sorted(data))

    def test_max_heap_insert_extract(self):
        h = MaxHeap()
        data = [5, 1, 3, 2, 4]
        for x in data:
            h.insert(x)
        out = [h.extract() for _ in range(len(h))]
        self.assertEqual(out, sorted(data, reverse=True))

    def test_build_heap_property(self):
        h = Heap(is_min=True)
        h.build_heap([3, 2, 5, 1, 4])
        # минимум должен быть в корне
        self.assertEqual(h.peek(), 1)

    def test_heapsort(self):
        arr = [3, 1, 4, 1, 5, 9, 2]
        self.assertEqual(heapsort(arr), sorted(arr))

    def test_heapsort_inplace(self):
        arr = [3, 1, 4, 1, 5, 9, 2]
        heapsort_inplace(arr)
        self.assertEqual(arr, sorted(arr))

    def test_priority_queue(self):
        pq = PriorityQueue[str]()
        pq.enqueue("low", priority=5)
        pq.enqueue("high", priority=1)
        pq.enqueue("mid", priority=3)
        self.assertEqual(pq.dequeue(), "high")
        self.assertEqual(pq.dequeue(), "mid")
        self.assertEqual(pq.dequeue(), "low")


if __name__ == "__main__":
    unittest.main()
