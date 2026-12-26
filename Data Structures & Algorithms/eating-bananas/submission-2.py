class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        ## total hours = ceil division each pile and add up
        # need total <= h
        # idea: min rate = 1, max rate = highest pile
        # go mid, and then raise or lower depending on its equivalence to h
        # how to ceil div each one without wasting time?
        
        low = 1
        high = 0
        for pile in piles:
            high = max(high, pile)
        best = high

        while (low <= high):
            mid = (low + high) // 2
            hours = 0
            for pile in piles:
                hours += -(pile // (- mid))
            if (hours > h):
                low = mid + 1
            else:
                high = mid - 1
                best = min(best, mid)
        return best