class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        list.sort(nums)
        ptr1 = 0
        print(nums)
        while (ptr1 < len(nums) - 2):
            target = 0 - nums[ptr1]
            ptr2 = ptr1 + 1
            ptr3 = len(nums) - 1
            while (ptr2 < ptr3):
                if (nums[ptr2] + nums[ptr3] == target):
                    output.append([nums[ptr1], nums[ptr2], nums[ptr3]])
                    ptr2 += 1
                    ptr3 -= 1
                    while (ptr2 < len(nums) - 1 and nums[ptr2 - 1] == nums[ptr2]): 
                        ptr2 += 1
                    while (ptr3 > ptr2 and nums[ptr3 + 1] == nums[ptr3]): 
                        ptr3 -= 1
                elif (nums[ptr2] + nums[ptr3] < target):
                    ptr2 += 1
                    while (ptr2 < len(nums) - 1 and nums[ptr2 - 1] == nums[ptr2]): 
                        ptr2 += 1
                else:
                    ptr3 -= 1
                    while (ptr3 > ptr2 and nums[ptr3 + 1] == nums[ptr3]): 
                        ptr3 -= 1
            ptr1 += 1
            while (ptr1 < len(nums) - 2 and nums[ptr1 - 1] == nums[ptr1]): 
                ptr1 += 1
        return output