class Solution:
    cnt = 0
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []

        while root or stack:
            while root:
                stack.append(root)
                root = root.left

            root = stack.pop()
            self.cnt += 1

            if self.cnt == k:
                return root.val

            root = root.right