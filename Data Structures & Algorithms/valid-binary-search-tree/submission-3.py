# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.helper(root, float("-inf"), float("inf"))

    def helper(self, root, leftVal, rightVal):
        if root is None:
            return True

        if not (leftVal < root.val < rightVal):
            return False
        
        l = self.helper(root.left, leftVal, root.val)
        r = self.helper(root.right, root.val, rightVal)

        return l and r 