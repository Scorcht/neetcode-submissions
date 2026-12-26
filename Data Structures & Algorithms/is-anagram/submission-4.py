class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alf = [0] * 26
        if (len(s) != len(t)):
            return False
        for ch in s:
            alf[ord(ch) - 97] += 1
        for ch in t:
            alf[ord(ch) - 97] -= 1
        if not any(alf):
            return True
        else:
            return False