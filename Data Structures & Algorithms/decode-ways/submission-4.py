class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {len(s): 1}
        for i in range(len(s)-1, -1, -1):
            if s[i] == "0":
                memo[i] = 0
            else:

                memo[i] = memo[i+1]

                if i + 1 < len(s) and 10 <= int(s[i:i+2]) <= 26:
                    memo[i] += memo[i+2]
                # memo[i] = total
                # return total
        return memo[0]