class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        output = []
        self.curr = ""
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
        def dfs(index):
            if index == len(digits):
                output.append(self.curr)
                return
            
            vals = trans[digits[index]]
            for letter in vals:
                self.curr = self.curr + letter
                dfs(index + 1)
                self.curr = self.curr[:index]
        if digits:
            dfs(0)
        return output
