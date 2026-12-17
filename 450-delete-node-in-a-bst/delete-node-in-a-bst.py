# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if root is None:
            return None
        if root.val == key:
            return self.deletion(root)
        temp = root
        while temp is not None:
                if temp.val > key:
                    if temp.left is not None and (temp.left.val == key):
                        temp.left = self.deletion(temp.left)
                        break
                    else:
                        temp = temp.left
                else:
                    if temp.right is not None and(temp.right.val == key):
                        temp.right = self.deletion(temp.right)
                        break
                    else:
                        temp = temp.right
        return root        
    def deletion(self , root):
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        else:
            right_child = root.right
            right_most = self.last_right(root.left)
            right_most.right = right_child
            return root.left

    def last_right(self , node):
        while node.right is not None:
            node = node.right
        return node