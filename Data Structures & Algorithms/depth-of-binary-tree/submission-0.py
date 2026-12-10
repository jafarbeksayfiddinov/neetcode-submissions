# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self,node,c_dep,max_dep):
        if node is None:
            return max_dep
        max_dep=max(max_dep,c_dep)

        if node.left is not None:
            max_dep=self.helper(node.left,c_dep+1,max_dep)
        if node.right is not None:
            max_dep=self.helper(node.right,c_dep+1,max_dep)
        return max_dep
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        return self.helper(root,1,0)