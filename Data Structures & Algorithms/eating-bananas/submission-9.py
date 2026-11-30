class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        res = 0
        maxPile = max(piles)

        left = 1
        right = maxPile

        while left <= right:
            speed = (left + right) // 2
            hours = 0
            for pile in piles:
                hours += (pile + speed - 1) // speed

            if hours <= h:
                res = speed
                right = speed - 1
            else:
                left = speed + 1

        return res