class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        prereqs = {i: [] for i in range(numCourses)}
        for course, pre in prerequisites:
            prereqs[course].append(pre)
        
        reached = set()
        
        def dfs(course):
            if course in reached:
                return False
            if prereqs[course] == []:
                return True
            
            reached.add(course)
            for pre in prereqs[course]:
                if not dfs(pre):
                    return False
            reached.remove(course)
            prereqs[course] = []
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False
        return True
            

