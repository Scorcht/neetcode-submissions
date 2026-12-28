import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for point in points:
            heap.append((math.sqrt(point[0]*point[0] + point[1]*point[1]), point))
        heapq.heapify(heap)
        output = []
        while k > 0:
            top = heapq.heappop(heap)
            output.append(top[1])
            k -= 1
        return output