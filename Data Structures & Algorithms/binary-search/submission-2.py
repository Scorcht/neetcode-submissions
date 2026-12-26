class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        mid = (right + left) // 2
        while (nums[mid] != target):
            if (left >= right):
                return -1
            elif (target < nums[mid]):
                right = mid - 1
            else:
                left = mid + 1
            mid = (right + left) // 2
        return mid
