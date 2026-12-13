class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        map = defaultdict(list)
        visited = set()

        for course, pre in prerequisites:
            map[course].append(pre)
        
        def dfs(course):
            if course in visited:
                return False

            if map[course] == []:
                return True

            visited.add(course)

            for c in map[course]:
                if not dfs(c):
                    return False
            visited.remove(course)
            map[course] = []
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False
        return True