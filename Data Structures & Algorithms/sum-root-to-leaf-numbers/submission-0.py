# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        def dfs(node,num):
            if not node:
                return 0
            if not node.left and not node.right:
                return num+node.val
            else:
                return dfs(node.left,(num+node.val)*10)+dfs(node.right,(num+node.val)*10)
        return dfs(root,0)