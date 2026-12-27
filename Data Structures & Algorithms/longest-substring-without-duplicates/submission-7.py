class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        res = deque([s[0]])
        best = 1
        for i in range(1, len(s)):
            while (s[i] in res):
                res.popleft()
            res.append(s[i])
            best = max(best, len(res))
        return best