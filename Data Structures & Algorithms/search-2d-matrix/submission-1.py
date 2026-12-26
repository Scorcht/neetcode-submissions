class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        up = 0
        down = len(matrix) - 1

        while(up <= down):
            avg = (up + down) // 2
            left = 0
            right = len(matrix[avg]) - 1
            while (left <= right):
                mid = (left + right) // 2
                if (matrix[avg][mid] == target):
                    return True
                elif (target < matrix[avg][mid]):
                    right = mid - 1
                else:
                    left = mid + 1
            if (target < matrix[avg][0]):
                down = avg - 1
            elif (target > matrix[avg][-1]):
                up = avg + 1
            else:
                return False
        return False