# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        leftSize = self.getSize(root.left) if root else 0
        if leftSize >= k:
            return self.kthSmallest(root.left, k)
        
        if leftSize + 1 == k:
            return root.val

        return self.kthSmallest(root.right, k - leftSize - 1)

        
    def getSize(self, node):
        if not node:
            return 0
        
        return 1 + self.getSize(node.left) + self.getSize(node.right)