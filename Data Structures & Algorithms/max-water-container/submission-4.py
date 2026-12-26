class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ptr1 = 0
        ptr2 = len(heights) - 1
        area = -1

        while (ptr1 < ptr2):
            dst = ptr2 - ptr1
            area = max(area, dst * min(heights[ptr1],heights[ptr2]))
            if (heights[ptr1] < heights[ptr2]):
                ptr1 += 1
            else:
                ptr2 -= 1
        return area

