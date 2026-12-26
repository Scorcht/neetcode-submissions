class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        mp = {}
        check = False
        for char in s1:
            if char not in mp:
                mp[char] = 1
            else:
                mp[char] += 1
        left = 0
        right = 0
        print(mp)
        while (not check and right < len(s2)):
            print([left, right, mp])
            if (s2[right] in mp):
                if (mp[s2[right]] != 0):
                    mp[s2[right]] -= 1
                else:
                    while (s2[left] != s2[right]):
                        if (s2[left] in mp):
                            mp[s2[left]] += 1
                        left += 1
                    left += 1
            else:
                while (left <= right):
                    if (s2[left] in mp):
                        mp[s2[left]] += 1
                    left += 1
            if (right - left + 1 == len(s1)):
                check = True
            right += 1
        return check