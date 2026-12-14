# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        self.max_sum = float("-inf")
        self.solve(root)
        return self.max_sum
    def solve(self ,root):
        if root is None:
            return 0
        left = self.solve(root.left)
        if left< 0:
            left =0
        right = self.solve(root.right)
        if right < 0:
            right = 0
        self.max_sum = max(self.max_sum , (root.val + left + right))
        return (root.val + max(left , right))

