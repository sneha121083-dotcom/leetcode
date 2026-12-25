from collections import defaultdict

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        prefix_counts = defaultdict(int)
        prefix_counts[0] = 1  # Base case: a path starting directly from the root

        def dfs(node: TreeNode | None, current_sum: int) -> int:
            if not node:
                return 0

            current_sum += node.val
            
            # Count valid sub-paths ending at the current node
            paths = prefix_counts[current_sum - targetSum]

            # Record current_sum for child nodes
            prefix_counts[current_sum] += 1

            paths += dfs(node.left, current_sum)
            paths += dfs(node.right, current_sum)

            # Backtrack: remove current_sum before moving to a sibling branch
            prefix_counts[current_sum] -= 1

            return paths

        return dfs(root, 0)
      
