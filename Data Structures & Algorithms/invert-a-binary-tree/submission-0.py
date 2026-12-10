# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertNode(self, node : TreeNode):
        if node:
            temp = node.left
            node.left = node.right
            node.right = temp
            self.invertNode(node.left)
            self.invertNode(node.right)
        

    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        self.invertNode(root)
        return root
            