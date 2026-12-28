import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = nums
        heapq.heapify(self.heap)
        while (len(self.heap) > k):
            heapq.heappop(self.heap)
        self.k = k

    def add(self, val: int) -> int:
        if len(self.heap) >= self.k:
            if self.heap[0] < val:
                heapq.heappop(self.heap)
                heapq.heappush(self.heap, val)
        else:
            heapq.heappush(self.heap, val)
        return self.heap[0]
