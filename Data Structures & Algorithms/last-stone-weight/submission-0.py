class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-n for n in stones]
        heapq.heapify(stones)
        while (stones):
            fst = -heapq.heappop(stones)
            if not stones:
                return fst
            snd = -heapq.heappop(stones)
            if (snd < fst):
                heapq.heappush(stones, snd-fst)

        return 0