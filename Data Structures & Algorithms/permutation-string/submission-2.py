class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        window = Counter(s1)
        seen = Counter(s2[:len(s1)])

        if window == seen:
            return True

        for r in range(len(s1), len(s2)):
            seen[s2[r-len(s1)]] -= 1
            seen[s2[r]] += 1
            if window == seen:
                return True
        
        return False