class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set()
        starts = set()
        for i in range(len(nums)):
            num_set.add(nums[i])
        for num in num_set:
            if num - 1 not in num_set:
                starts.add(num)
        max = 0
        for start in starts:
            count = 1
            while start + count in num_set:
                count += 1
            if count > max:
                max = count
        return max
        