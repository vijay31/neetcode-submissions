# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p, q) -> bool:
        if p is None and q is None:
            return True
        if p is None or q is None or p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right) 

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        queue = deque()
        queue.append(root)

        while queue:
            node = queue.popleft()
            if self.isSameTree(node, subRoot):
                return True
            else:
                if node.left is not None : queue.append(node.left)
                if node.right is not None: queue.append(node.right)
        return False

