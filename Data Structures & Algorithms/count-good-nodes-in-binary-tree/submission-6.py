# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if root is None:
            return 0

        cnt = 0
        stack = [(root, root.val)] #[node, maxSoFar]

        while stack:
            node, maxSoFar = stack.pop()
            if  node.val >= maxSoFar:
                cnt += 1
            newMax = max(node.val, maxSoFar)

            if node.left:
                stack.append((node.left, newMax))

            if node.right:
                stack.append((node.right, newMax))

        return cnt