class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        in_degree = [0 for i in range(numCourses)]
        pre_map = defaultdict(list)
        finish = 0


        for src, dest in prerequisites:
            in_degree[src] += 1
            pre_map[dest].append(src)
        
        queue = deque()
        for i in range(numCourses):
            if in_degree[i] == 0:
                queue.append(i)

        while queue:
            course = queue.popleft()
            finish += 1
            for nei in pre_map[course]:
                in_degree[nei] -=1
                if in_degree[nei] == 0:
                    queue.append(nei)

        return finish == numCourses
