class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        phone_map = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
        }
        res = []

        def backtrack(index: int, path: list[str]):
            # Base case: combination reaches the length of input digits
            if index == len(digits):
                res.append("".join(path))
                return

            # Explore every letter mapped to the current digit
            for letter in phone_map[digits[index]]:
                path.append(letter)
                backtrack(index + 1, path)
                path.pop()  # Backtrack

        backtrack(0, [])
        return res
