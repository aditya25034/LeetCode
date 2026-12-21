# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        return self.solve(root)
    def solve(self , root):
        
        if root is None:
            return 0
        
        left = self.solve(root.left)
        
        right = self.solve(root.right)

        if left ==0 or right ==0:
            return 1+max(left , right)
        
        return 1+min(left , right)
