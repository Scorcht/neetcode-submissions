class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        deq = deque()
        maxVal = []
        left = 0
        right = 0
        
        while (right < len(nums)):
            while (deq and nums[deq[-1]] < nums[right]):
                deq.pop()
            deq.append(right)

            if (left > deq[0]):
                deq.popleft()
            if (right >= k - 1):
                maxVal.append(nums[deq[0]])
                left += 1
            right += 1
        return maxVal