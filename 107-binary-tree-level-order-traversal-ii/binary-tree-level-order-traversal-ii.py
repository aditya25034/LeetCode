# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrderBottom(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return []
        result = []
        queue = deque()
        queue.append(root)
        while len(queue) != 0:
            level = []
            for _ in range(len(queue)):
                e = queue.popleft()
                level.append(e.val)
                if e.left is not None:
                    queue.append(e.left)
                if e.right is not None:
                    queue.append(e.right)
            result.append(level)
        j=len(result)-1
        i=0
        while i<j:
            result[i] , result[j] = result[j] , result[i]
            i+=1
            j-=1
        return result
                    