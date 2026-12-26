class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        ptr1 = 0
        ptr2 = 1
        for i in range(len(numbers) - 1, 0, -1):
            ptr1 = i
            ptr2 = 0
            while (numbers[ptr1] + numbers[ptr2] <= target and ptr2 < ptr1):
                if (numbers[ptr1] + numbers[ptr2] == target):
                    return [ptr2 + 1, ptr1 + 1]
                else:
                    ptr2 += 1

