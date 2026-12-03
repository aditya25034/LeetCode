# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        if not root:
            return
        arr = []
        self.preorder(root,arr)
        self.flatten_tree(root, arr , 1)
        
    def preorder(self ,root , arr):
        if not root:
            return
        arr.append(root)
        self.preorder(root.left,arr)
        self.preorder(root.right,arr)
    
    def flatten_tree(self , root , arr , count):
        if not root:
            return
        root.left = None
        if count< len(arr): 
            root.right = arr[count]
            self.flatten_tree(root.right , arr , count+1)
        else:
            root.right = None