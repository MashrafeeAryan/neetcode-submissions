class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
        Koko's speed  is from range [1,max(piles)]
        we are tryign to find a possible speed that fits in the range and is less than h. hwoever, we are aso tryignto find th eminimum
        """

        # we can do a binary search

        l, r = 1, max(piles)
        minHours = max(piles)
        while l < r:
            mid = (l+r)//2
            # we want to see if the speed we are using is less than h
            # so
            hours = 0
            for pile in piles:
                # pile/speed = h
                hours+= math.ceil(pile/mid)
            if hours <= h:
                r = mid

            else:
                l = mid + 1
        return l