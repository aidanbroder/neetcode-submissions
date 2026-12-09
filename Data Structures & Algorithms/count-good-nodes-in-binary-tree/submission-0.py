# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        m = float('inf') * -1
        return self.isGood(root, m)

    def isGood(self, root: TreeNode, m):
        if not root:
            return 0

        # current root is good
        if root.val >= m:
            m = root.val
            return 1 + self.isGood(root.left, m) + self.isGood(root.right, m)

        return self.isGood(root.left, m) + self.isGood(root.right, m)

        