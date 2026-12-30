class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        output = []
        trans = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }
        def dfs(index, curr):
            if index == len(digits):
                output.append(curr)
                return
            
            vals = trans[digits[index]]
            for letter in vals:
                dfs(index + 1, curr + letter)
                
        if digits:
            dfs(0, "")
        return output
