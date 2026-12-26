class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        mult_l = [None] * len(nums)
        mult_r = [None] * len(nums)
        prod = [None] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                mult_l[i] = 1
            else:
                mult_l[i] = mult_l[i - 1] * nums[i - 1]
        for i in reversed(range(len(nums))):
            if i == len(nums) - 1:
                mult_r[i] = 1
            else:
               mult_r[i] = mult_r[i + 1] * nums[i + 1]
        for i in range(len(nums)):
            prod[i] = mult_l[i] * mult_r[i]
        return prod