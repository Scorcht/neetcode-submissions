class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        pre_map = {i: [] for i in range(numCourses)}
        for course, pre in prerequisites:
            pre_map[course].append(pre)

        output = []
        seen = set()
        reached = set()
        def dfs(course):
            if course in reached:
                return False
            if pre_map[course] == []:
                if course not in seen:
                    output.append(course)
                    seen.add(course)
                return True
            
            reached.add(course)
            for pre in pre_map[course]:
                if not dfs(pre):
                    return False
            if course not in seen:
                output.append(course)
                seen.add(course)
            reached.remove(course)
            pre_map[course] = []
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return []
        return output
        