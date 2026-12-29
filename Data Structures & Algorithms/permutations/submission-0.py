class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        output = []
        subset = [None] * len(nums)
        def dfs(index):
            if index == len(subset):
                output.append(subset.copy())
            for i in range(len(nums)):
                if subset[i] == None:
                    subset[i] = nums[index]
                    dfs(index + 1)
                    subset[i] = None
        dfs(0)
        return output