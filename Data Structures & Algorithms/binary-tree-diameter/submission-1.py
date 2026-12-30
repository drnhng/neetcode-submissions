# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        def calc(self, root: Optional[TreeNode]):
            nonlocal res
            if not root:
                return 0
            l = calc(self, root.left)
            r = calc(self, root.right)
            diameter = l + r
            res = max(res, diameter)
            return max(l,r)+1

        calc(self, root)
        return res