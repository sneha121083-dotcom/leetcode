from collections import deque
from typing import List


class Solution:

  def orangesRotting(self, grid: List[List[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh_count = 0

    # 1. Enqueue all initially rotten oranges and count fresh ones
    for r in range(rows):
      for c in range(cols):
        if grid[r][c] == 2:
          queue.append((r, c))
        elif grid[r][c] == 1:
          fresh_count += 1

    # If there are no fresh oranges to begin with, 0 minutes are needed
    if fresh_count == 0:
      return 0

    minutes = 0
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    # 2. Spread rot level by level (1 level = 1 minute)
    while queue and fresh_count > 0:
      minutes += 1
      for _ in range(len(queue)):
        r, c = queue.popleft()
        for dr, dc in directions:
          nr, nc = r + dr, c + dc
          # Check grid boundaries and if the neighbor is a fresh orange
          if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
            grid[nr][nc] = 2  # Mark as rotten
            fresh_count -= 1
            queue.append((nr, nc))

    # 3. Return minutes if all fresh oranges rotted, otherwise -1
    return minutes if fresh_count == 0 else -1
