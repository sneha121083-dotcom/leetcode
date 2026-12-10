class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res = []

        def backtrack(start: int, path: list[int], remaining: int):
            # Base case: valid combination found
            if len(path) == k and remaining == 0:
                res.append(path[:])
                return
            
            # Pruning: stop if path exceeds k elements or remaining sum goes negative
            if len(path) > k or remaining < 0:
                return

            # Explore candidates from 'start' up to 9
            for num in range(start, 10):
                # Early exit since subsequent numbers will only be larger
                if num > remaining:
                    break
                
                path.append(num)
                # Move to num + 1 so each number is used at most once
                backtrack(num + 1, path, remaining - num)
                path.pop()  # Backtrack

        backtrack(1, [], n)
        return res
