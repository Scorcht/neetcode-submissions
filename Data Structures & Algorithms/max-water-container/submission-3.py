class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # want to maximize (distance between 2) * (height of shorter)
        ptr1 = 0
        ptr2 = len(heights) - 1
        if (heights[ptr1] < heights[ptr2]):
            area = heights[ptr1] * (len(heights) - 1)
        else:
            area = heights[ptr2] * (len(heights) - 1)
        
        stp = False

        while (ptr1 < ptr2):
            print([ptr1, ptr2])
            dst = ptr2 - ptr1 - 1
            if (heights[ptr1 + 1] < heights[ptr2]):
                pot1 = heights[ptr1 + 1] * dst
            else:
                pot1 = heights[ptr2] * dst
            if (heights[ptr2 - 1] < heights[ptr1]):
                pot2 = heights[ptr2 - 1] * dst
            else:
                pot2 = heights[ptr1] * dst
            if (heights[ptr1] < heights[ptr2]):
                ptr1 += 1
                if (pot1 > area):
                    area = pot1
            else:
                ptr2 -= 1
                if (pot2 > area):
                    area = pot2
        return area

