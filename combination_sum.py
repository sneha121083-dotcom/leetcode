class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        res: list[list[int]] = []
        path: list[int] = []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                res.append(path.copy())
                return

            for i in range(start, len(candidates)):
                num = candidates[i]
                if num > remaining:
                    break

                path.append(num)
                backtrack(i, remaining - num)  # reuse index i
                path.pop()

        backtrack(0, target)
        return res
