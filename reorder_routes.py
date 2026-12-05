from collections import defaultdict

class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        # Store (neighbor, cost) where cost = 1 if original road goes curr -> neighbor
        adj = defaultdict(list)
        for u, v in connections:
            adj[u].append((v, 1))  # Points away from u; needs reversal if traversed u -> v
            adj[v].append((u, 0))  # Points toward v; already valid if traversed v -> u

        visited = {0}
        stack = [0]
        changes = 0

        while stack:
            curr = stack.pop()
            for neighbor, cost in adj[curr]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    changes += cost
                    stack.append(neighbor)

        return changes
