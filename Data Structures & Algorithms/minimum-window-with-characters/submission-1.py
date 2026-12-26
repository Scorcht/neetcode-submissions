class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # Initialize pointers, minSubstring, and necessary characters
        left = 0
        right = 0
        match = 0
        count = 0
        best = ""
        tMap = {}
        # Creates a map of the letters in t with their count
        for char in t:
            if char not in tMap:
                tMap[char] = 1
                count += 1
            else:
                tMap[char] += 1
        
        sMap = {}
        #Main while loop running over all letters in s, 
        #shrinking left if its not something in t
        while (right < len(s)):

            # add count to map if current char in t
            if (s[right] in tMap):
                if (s[right] not in sMap):
                    sMap[s[right]] = 1
                else:
                    sMap[s[right]] += 1
                
                if (sMap[s[right]] == tMap[s[right]]):
                    match += 1

            if (match == count):
                while (match == count):
                    print("test")
                    if (right - left + 1 < len(best) or best == ""):
                        best = s[left : right + 1]
                    if (s[left] in sMap):
                        sMap[s[left]] -= 1
                        if (sMap[s[left]] < tMap[s[left]]):
                            match -= 1
                    left += 1
                
            right += 1
        return best




