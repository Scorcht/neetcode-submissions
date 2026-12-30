class Solution:
    def partition(self, s: str) -> List[List[str]]:
        output = []
        curr = []
        def isPal(left, right):
            while left < right:
                if (s[left] != s[right]):
                    return False
                left += 1
                right -= 1
            return True
        
        def dfs(index):
            if index == len(s):
                output.append(curr.copy())
                return
            
            for snd in range(index, len(s)):
                if isPal(index, snd):
                    curr.append(s[index:snd + 1])
                    dfs(snd + 1)
                    curr.pop()
        dfs(0)
        return output
        