# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        queue1 = deque()
        queue2 = deque()

        queue1.append(p)
        queue2.append(q)

        while queue1 and queue2:
            if len(queue1) != len(queue2):
                return False
            for i in range(len(queue1)):
                child1 = queue1.popleft()
                child2 = queue2.popleft()
                if child1 is None and child2 is None:
                    continue
                if child1 is None or child2 is None or child1.val != child2.val:
                    return False
                queue1.append(child1.left)
                queue1.append(child1.right)
                queue2.append(child2.left)
                queue2.append(child2.right)        
        return True