class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ptr1 = 0
        best = 1
        mp = {s[ptr1]: 1}
        curr = 1
        for ptr2 in range(1, len(s)):
            print([curr,mp,k,ptr2,ptr1])
            if (s[ptr2] not in mp):
                mp[s[ptr2]] = 1
            else:
                mp[s[ptr2]] += 1
            if (mp[s[ptr2]] > curr):
                curr = mp[s[ptr2]]
            if (curr + k < ptr2 - ptr1 + 1):
                mp[s[ptr1]] -= 1
                if (best < ptr2 - ptr1):
                    best = ptr2 - ptr1
                ptr1 += 1
        if (curr + k > best):
            if (curr + k <= len(s)):
                best = curr + k
            else:
                best = len(s)
        return best
            