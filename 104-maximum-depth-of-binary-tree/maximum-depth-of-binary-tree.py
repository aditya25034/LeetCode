# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        return self.solve(root)

    def solve(self ,root):
        if root is None:
            return 0
        left_height = self.solve(root.left)
        right_height = self.solve(root.right)
        return 1 + max(left_height , right_height)