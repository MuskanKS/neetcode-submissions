# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Custom:
    height = 0
    balanced = True
    def __init__(self, height, balanced):
        self.height = height
        self.balanced = balanced

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.helper(root).balanced

    def helper(self, root)-> Custom:
        if root is None:
            return Custom(0, True)

        left = self.helper(root.left)
        if not left.balanced:
            return Custom(0, False)
        right = self.helper(root.right)
        if not right.balanced:
            return Custom(0, False)

        height = 1 + max(left.height, right.height)
        balanced = left.balanced and right.balanced and abs(left.height - right.height) <= 1

        return Custom(height, balanced)

        