class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = [0]*(n + 1)
        dp[0] = 1
        
        for i in range(1, n + 1):
            # decode 1 digit
            if s[i-1] != "0":
                dp[i] += dp[i-1] # If the last digit is valid, all ways of decoding the preceding part can be extended by appending this character
            
            # decode 2 digits
            if i >= 2 and 10 <= int(s[i-2:i]) <= 26:
                dp[i] += dp[i-2] # If the last 2 digits form a number between 10 and 26, all ways of decoding the preceding part remain valid
        
        return dp[-1]