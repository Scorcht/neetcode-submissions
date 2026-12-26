class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tprime = "" + t
        if (len(s) != len(t)):
            return False
        for i in range(len(s)):
            if (s[i] in tprime):
                tprime = tprime[0:tprime.find(s[i])] + "*" + tprime[(tprime.find(s[i]) + 1):len(tprime)]
            else:
                return False
        return True