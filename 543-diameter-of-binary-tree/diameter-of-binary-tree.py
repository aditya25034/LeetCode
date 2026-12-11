# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0
        self.solve(root, self.diameter)
        return self.diameter
    def solve(self,root,diameter):
        if root is None:
            return 0
        left = self.solve(root.left,self.diameter)
        right = self.solve(root.right, self.diameter)
        if left+right> self.diameter:
            self.diameter = left + right
        return 1+ max(left , right)