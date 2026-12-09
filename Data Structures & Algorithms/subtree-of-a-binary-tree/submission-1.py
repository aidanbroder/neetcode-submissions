# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False

        if self.isTree(root, subRoot):
            return True

        return self.isSubtree(root.right, subRoot) or self.isSubtree(root.left, subRoot)
        
    def isTree(self, r, s):
        if r and s and r.val == s.val:
            return self.isTree(r.left, s.left) and self.isTree(r.right, s.right)
        if not r and not s:
            return True
        return False


       
            

        
