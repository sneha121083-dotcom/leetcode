class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        
        # Create a (m + 1) x (n + 1) DP table initialized with 0s
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        # Build the table bottom-up
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    # Characters match: add 1 to the result of the previous prefixes
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                else:
                    # Characters don't match: take the max by skipping a character from either string
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
                    
        return dp[m][n]
