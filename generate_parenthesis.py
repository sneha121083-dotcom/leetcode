class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        path = []

        def backtrack(open_count: int, close_count: int):
            # Base case: all n pairs are used
            if open_count == n and close_count == n:
                res.append("".join(path))
                return

            # Choice 1: Add '(' if we still have opening brackets available
            if open_count < n:
                path.append("(")
                backtrack(open_count + 1, close_count)
                path.pop()  # Backtrack

            # Choice 2: Add ')' if there is an unmatched '('
            if close_count < open_count:
                path.append(")")
                backtrack(open_count, close_count + 1)
                path.pop()  # Backtrack

        backtrack(0, 0)
        return res
