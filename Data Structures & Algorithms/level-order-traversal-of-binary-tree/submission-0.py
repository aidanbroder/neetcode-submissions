# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = deque()
        res = []
        cur = root
        q.append(cur)

        while cur:
            qLen = len(q)
            cur = None
            lvl = []
            for i in range(qLen):
                cur = q.popleft()
                lvl.append(cur.val)
                if cur.left: q.append(cur.left)
                if cur.right: q.append(cur.right)
            
            if lvl: res.append(lvl)
        
        return res

