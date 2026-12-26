class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        best = 0
        for i in range(len(heights)):
            while (stack and heights[stack[-1]] > heights[i]):
                print (stack)
                j = stack.pop()
                if (not stack):
                    best = max(best, heights[j] * i)
                else:
                    best = max(best, heights[j] * (i - stack[-1] - 1))
            stack.append(i)
        while (stack):
            j = stack.pop()
            if (not stack):
                best = max(best, heights[j] * len(heights))
            else:
                best = max(best, heights[j] * (len(heights) - stack[-1] - 1))
        return best