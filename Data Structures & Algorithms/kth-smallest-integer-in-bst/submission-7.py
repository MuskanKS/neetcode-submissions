# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    cnt = 0
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if root is None:
            return None
        
        left = self.kthSmallest(root.left, k)
        if left is not None:
            return left

        self.cnt += 1
        if k == self.cnt:
            return root.val

        right = self.kthSmallest(root.right, k)
        if right is not None:
            return right
        return None