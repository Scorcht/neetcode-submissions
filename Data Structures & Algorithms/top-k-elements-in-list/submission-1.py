class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapper = {}
        
        for num in nums:
            if num in mapper:
                mapper[num] += 1
            else:
                mapper[num] = 1
        
        counter = [[] for i in range(len(nums) + 1)]
        for key, val in mapper.items():
            counter[val].append(key)
        
        ret = []
        for i in range(len(counter) - 1, 0, -1):
            for num in counter[i]:
                if len(ret) == k:
                    return ret
                ret.append(num)
        return ret




