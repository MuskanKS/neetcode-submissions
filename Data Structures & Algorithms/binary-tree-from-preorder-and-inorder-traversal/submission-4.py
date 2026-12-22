# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if len(preorder) != len(inorder):
            return None
        self.preorder = preorder
        #hashmap for faster lookup of inorder
        self.hm = {}
        for idx, value in enumerate(inorder):
            self.hm[value] = idx
        self.rootIdx = 0
        return self.helper(0, len(inorder) - 1)
        
    def helper(self, left, right):
        if left > right:
            return None
        root_value = self.preorder[self.rootIdx]
        self.rootIdx += 1
    
        root = TreeNode(root_value)
        middle = self.hm[root_value]

        root.left = self.helper(left, middle-1)
        root.right = self.helper(middle+1, right)

        return root
