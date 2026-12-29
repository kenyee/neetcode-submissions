class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #hours += (pile + k - 1) // k
        # binary search for min speed
        left = 1
        right = max(piles)
        valid_speed = 0
        while left <= right:
            k = (left+right)//2
            hours = 0

            for pile in piles:
                hours += (pile + k - 1) // k
                
            if hours <= h:
                valid_speed = k
                right = k-1
            else:
                left = k+1
        return valid_speed