class Solution:
    def trap(self, height: List[int]) -> int:
        # the start is a bar, and then the end is any bar that is equal
        # or taller in height, and then it resets from that bar
        # the water trapped in between can be calced from subtracting the inbetweens
        ptr1 = 0
        ptr2 = len(height) - 1
        area = 0
        bigLeft = height[ptr1]
        bigRight = height[ptr2]
        while (ptr1 < ptr2):
            bigLeft = max(bigLeft,height[ptr1])
            bigRight = max(bigRight, height[ptr2])
            lefter = bigLeft > bigRight
            if (not lefter):
                area += min(bigLeft,bigRight) - height[ptr1]
                ptr1 += 1
            else:
                area += min(bigLeft,bigRight) - height[ptr2]
                ptr2 -= 1
        return area

