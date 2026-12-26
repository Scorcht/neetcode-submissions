class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        sort = []
        for i in range(len(position)):
            sort.append((position[i],speed[i]))
        sort.sort(reverse = True)

        for i in range(len(sort)):
            time = (target - sort[i][0])/sort[i][1]
            if (stack):
                if (time > stack[-1]):
                    stack.append(time)
            else:
                stack.append(time)
        return len(stack)