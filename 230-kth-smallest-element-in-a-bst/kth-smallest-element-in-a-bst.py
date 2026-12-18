# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.count = 0
        self.ans = 0
        self.inorder(root, k)
        return self.ans
        
    
    def inorder(self, root , k):
        if root is None or self.count >= k:
            return 
        self.inorder(root.left ,k)

        self.count+=1
        if self.count == k:
            self.ans = root.val
        
        self.inorder(root.right , k)