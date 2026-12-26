class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = 0
        hashmap = {}
        count = 0
        ptr1 = 0
        for ptr2 in range(len(s)):
            if (s[ptr2] in hashmap and hashmap.get(s[ptr2]) >= ptr1):
                ptr1 = hashmap.get(s[ptr2]) + 1
                hashmap[s[ptr2]] = ptr2
            else:
                hashmap[s[ptr2]] = ptr2
                if (ptr2 - ptr1 + 1 > best):
                    best = ptr2 - ptr1 + 1
        return best