class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numbers = []
        count = []
        for num in nums:
            if num in numbers:
                x = numbers.index(num)
                count[x] += 1
                while x != 0 and count[x] >= count[x-1]:
                    e = count.pop(x)
                    f = numbers.pop(x)
                    numbers.insert(x-1, f)
                    count.insert(x-1, e)
                    x = x - 1
            else:
                numbers.append(num)
                count.append(1)
        return numbers[0:k]




