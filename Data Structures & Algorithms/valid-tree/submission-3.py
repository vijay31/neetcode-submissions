class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        parent = [i for i in range(n)]
        components = n

        def find(node):
            if parent[node] != node:
                node = parent[node]
                return find(node)
            return node

        def union(node1, node2):
            nonlocal components
            parent1 = find(node1)
            parent2 = find(node2)
            if parent1 == parent2:
                return False
            components -= 1
            parent[parent1] = parent2
            return True
        
        for u, v in edges:
            if not union(u, v):
                return False
        return components == 1
        

        

        

        







