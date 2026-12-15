class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [i for i in range(n)]

        def find(node):
            if parent[node] != node:
                return find(parent[node])
            return node
        
        def union(node1, node2):
            parent1 = find(node1)
            parent2 = find(node2)

            if parent1 != parent2:
                parent[parent1]= parent2
        
        for node1, node2 in edges:
            union(node1, node2)
        
        result = 0
        for i in range(n):
            if parent[i] == i:
                result += 1
        return result
