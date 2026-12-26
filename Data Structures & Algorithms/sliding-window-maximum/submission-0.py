class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        maxVal = []
        pointer = 0
        while (pointer < len(nums)):
            heapq.heappush_max(heap, (nums[pointer], pointer))
            if (pointer >= k - 1):
                while (heap[0][1] <= pointer - k):
                    heapq.heappop_max(heap)
                maxVal.append(heap[0][0])
            pointer += 1
        return maxVal