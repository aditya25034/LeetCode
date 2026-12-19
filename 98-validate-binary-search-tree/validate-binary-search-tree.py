# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        self.value = float("-inf")
        self.flag = True
        self.inorder(root)
        return self.flag
        

    def inorder(self , root ):
        if root.left is not None:
            self.inorder(root.left)
            
        if root.val <= self.value:
            self.flag = False
        else:
            self.value = root.val

        if root.right is not None:
            self.inorder(root.right)


    def is_sorted(self ,arr):
        for i in range(len(arr)-1):
            if arr[i] >= arr[i+1]:
                return False
        return True
