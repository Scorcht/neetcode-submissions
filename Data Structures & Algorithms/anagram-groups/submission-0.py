class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        arr = [[strs[0]]]
        alf1 = [0] * 26
        for ch in strs[0]:
                alf1[ord(ch) - 97] += 1
        alph = [alf1]
        for  i in range(1, len(strs)):
            flag = False
            alf = [0] * 26
            for ch in strs[i]:
                alf[ord(ch) - 97] += 1
            for j in range(len(alph)):
                if (alph[j] == alf):
                    arr[j].append(strs[i])
                    flag = True
            if not flag:
                alph.append(alf)
                arr.append([strs[i]])
        return arr  
