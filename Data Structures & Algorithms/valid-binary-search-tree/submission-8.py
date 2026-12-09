# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        s = float('-inf')
        l = float('inf')

        def dfs(node, s, l):
            if not node:
                return True
            if not (s < node.val < l):
                return False
            
            return dfs(node.left, s, node.val) and dfs(node.right, node.val, l)

        return dfs(root, s, l)