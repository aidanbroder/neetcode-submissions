# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        p_list = []
        q_list = []

        def build_list(root, lst):
            if not root:
                lst.append(None)
                return None
            
            lst.append(root.val)
            build_list(root.left, lst)
            build_list(root.right, lst)
        
        build_list(p, p_list)
        build_list(q, q_list)
        return p_list == q_list
            