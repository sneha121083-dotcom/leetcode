# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node: TreeNode | None, max_so_far: int) -> int:
            if not node:
                return 0

            good = 1 if node.val >= max_so_far else 0
            next_max = max(max_so_far, node.val)

            return (
                good
                + dfs(node.left, next_max)
                + dfs(node.right, next_max)
            )

        return dfs(root, root.val)
