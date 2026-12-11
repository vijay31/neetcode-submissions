# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:    
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maximumPath = root.val
        def preOrder(node) :
            nonlocal maximumPath
            if not node:
                return 0
            
            selfVal = node.val
            left = max(preOrder(node.left), 0)
            right = max(preOrder(node.right), 0)

            pathSum = selfVal + left+right

            maximumPath = max(maximumPath, pathSum)
            return max(selfVal+left, selfVal+right)
            
        # def maxPath(node) -> int:
        #     nonlocal maximumPath
        #     if not node:
        #         return 0

        #     leftPath = maxPath(node.left)
        #     rightPath = maxPath(node.right)

        #     pathSum = max(
        #         node.val + leftPath + rightPath, 
        #         node.val + max(max(leftPath, rightPath), 0)
        #         )
        #     maximumPath = max(maximumPath, pathSum)
        #     return pathSum
        preOrder(root)
        return maximumPath
