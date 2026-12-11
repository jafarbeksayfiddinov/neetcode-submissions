# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:     # Base case where has a empty tree or finish traversal
            return True
        if p and q and p.val == q.val:   # Continue traversal when node is the same
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        else:       # Any not equal node, not the same tree
            return False