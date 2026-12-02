# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        self.max_length = 0

        def dfs(node: TreeNode | None, go_left: bool, steps: int) -> None:
            if not node:
                return

            self.max_length = max(self.max_length, steps)

            if go_left:
                # Continue the zigzag by going left, expecting right next
                dfs(node.left, False, steps + 1)
                # Or start a fresh zigzag path by going right, expecting left next
                dfs(node.right, True, 1)
            else:
                # Continue the zigzag by going right, expecting left next
                dfs(node.right, True, steps + 1)
                # Or start a fresh zigzag path by going left, expecting right next
                dfs(node.left, False, 1)

        # Start from root expecting to go left or right, with 0 steps taken so far
        dfs(root, True, 0)
        dfs(root, False, 0)

        return self.max_length
