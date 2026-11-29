import math
class Solution:
    def eatingSpeed(self, piles: List[int], b: int) -> int:
        time = 0
        for pile in piles:
            time += math.ceil(pile / b)
        return time

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low, high = 1, max(piles)
        while low <= high:
            mid = (low+high)//2
            time = self.eatingSpeed(piles, mid)

            if time > h:
                low = mid + 1
            else:
                high = mid - 1
        
        return low
