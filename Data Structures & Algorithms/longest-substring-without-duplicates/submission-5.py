class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res, l = 0, 0
        seen = {}

        for r in range(len(s)):
            if s[r] in seen:
                l = max(l, seen[s[r]]+1)
            seen[s[r]] = r
            res = max(r-l+1, res)
        
        return res