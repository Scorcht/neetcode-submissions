class Solution:
    def findMin(self, nums: List[int]) -> int:
        #thinking: we know its the min if its less than the one to its left
        # if none are less than left, its 1st
        # how do we navigate?
        # left, right | if nums[left] < nums[right] then its not inside
        # if leftVal > rightVal its inside
        # if mid < leftVal then its between them, if its 

        
        left = 0
        right = len(nums) - 1

        while (left < right):
            mid = (left + right) // 2
            if (nums[left] > nums[mid]):
                right = mid
            elif (nums[right] < nums[mid]):
                left = mid + 1
            else:
                return nums[left]
        return nums[left]
