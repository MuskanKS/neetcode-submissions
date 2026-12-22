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

        count = 0
        stack = []
        stack.append([root, root.val])      #curr, maxsofar

        while stack:
            currNode, maxSoFar = stack.pop()
            if maxSoFar <= currNode.val:
                count += 1
                maxSoFar = currNode.val
            
            if currNode.left:
                stack.append([currNode.left, maxSoFar])
            
            if currNode.right:
                stack.append([currNode.right, maxSoFar])

        return count