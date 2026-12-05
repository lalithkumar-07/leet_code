# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        def inorder(p,q):
            t=False
            if not p and not q:
                return True
            if not q or not p:
                return False
            if p.val!=q.val:
                return False
            else:
                t=inorder(p.left,q.left) and inorder(p.right,q.right)
            return t
        return inorder(p,q)