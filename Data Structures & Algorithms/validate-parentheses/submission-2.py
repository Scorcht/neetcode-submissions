class Solution:
    def isValid(self, s: str) -> bool:
        openBrackets = []
        possible = {"[" : "]", "{" : "}", "(" : ")"}
        for c in s:
            if (c in possible):
                openBrackets.append(c)
            elif (openBrackets and possible[openBrackets.pop()] == c):
                continue
            else:
                return False
        
        return not openBrackets
            
                 