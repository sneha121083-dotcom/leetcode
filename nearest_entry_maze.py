from collections import deque
from typing import List


class Solution:

  def nearestExit(self, maze: List[List[str]], entrance: List[int]) -> int:
    rows, cols = len(maze), len(maze[0])
    start_r, start_c = entrance

    # Queue stores (row, col, steps_taken)
    queue = deque([(start_r, start_c, 0)])

    # Mark entrance as visited by turning it into a wall
    maze[start_r][start_c] = '+'

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
      r, c, steps = queue.popleft()

      for dr, dc in directions:
        nr, nc = r + dr, c + dc

        # Check boundaries and ensure the cell is an unvisited empty path
        if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == '.':
          # Check if this valid empty cell is on the border of the maze
          if nr == 0 or nr == rows - 1 or nc == 0 or nc == cols - 1:
            return steps + 1

          # Mark as visited and continue exploring
          maze[nr][nc] = '+'
          queue.append((nr, nc, steps + 1))

    return -1

