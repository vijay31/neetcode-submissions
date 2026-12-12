"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        nodeMap = {}

        def copyNode(n):
            if n.val in nodeMap:
                return nodeMap[n.val]
            
            newNode = Node(n.val)
            nodeMap[n.val] = newNode

            for nei in n.neighbors:
                newNode.neighbors.append(copyNode(nei))

            return newNode

        return copyNode(node)


        
