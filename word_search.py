class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int, idx: int) -> bool:
            if idx == len(word):
                return True
            if (
                r < 0
                or r >= rows
                or c < 0
                or c >= cols
                or board[r][c] != word[idx]
            ):
                return False

            temp = board[r][c]
            board[r][c] = "#"  # mark cell as visited in current path

            found = (
                dfs(r + 1, c, idx + 1)
                or dfs(r - 1, c, idx + 1)
                or dfs(r, c + 1, idx + 1)
                or dfs(r, c - 1, idx + 1)
            )

            board[r][c] = temp  # restore character on backtrack
            return found

        return any(
            dfs(r, c, 0) for r in range(rows) for c in range(cols)
        )
