# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidTree(self, root, lowerLimit, upperLimit) -> bool:
        
        if not root:
            return True
        
        if  root.val <= lowerLimit  or root.val >= upperLimit: 
            return False

        return self.isValidTree(root.left, lowerLimit , root.val) and self.isValidTree(root.right, root.val, upperLimit)
        


    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.isValidTree(root, -math.inf, math.inf)