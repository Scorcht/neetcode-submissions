class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        output = []
        subset = []
        def dfs(index, total):
            if (total == target):
                output.append(subset.copy())
                return
            if (total > target or index >= len(candidates)):
                return
            subset.append(candidates[index])
            dfs(index + 1, total + candidates[index])
            subset.pop()
            while (index + 1 < len(candidates) and candidates[index] == candidates[index + 1]):
                index += 1
            dfs(index + 1, total)
        dfs(0, 0)
        return output