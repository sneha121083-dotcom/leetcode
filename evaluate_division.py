from collections import defaultdict, deque

class Solution:
    def calcEquation(
        self,
        equations: list[list[str]],
        values: list[float],
        queries: list[list[str]],
    ) -> list[float]:
        # Build weighted bidirectional graph
        graph = defaultdict(list)
        for (a, b), val in zip(equations, values):
            graph[a].append((b, val))
            graph[b].append((a, 1.0 / val))

        def bfs(start: str, end: str) -> float:
            # Edge cases: undefined variable or self-division
            if start not in graph or end not in graph:
                return -1.0
            if start == end:
                return 1.0

            queue = deque([(start, 1.0)])
            visited = {start}

            while queue:
                curr, prod = queue.popleft()
                if curr == end:
                    return prod

                for neighbor, weight in graph[curr]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, prod * weight))

            return -1.0

        return [bfs(c, d) for c, d in queries]
