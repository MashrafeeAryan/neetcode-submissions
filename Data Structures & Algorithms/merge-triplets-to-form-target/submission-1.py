class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        """
        1. we throw away any numbers greater than correspondin numeb in targets.
        2. we just need to find the max of every triplet and match it to target


        """
        results = [0,0,0] 


        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue
            results[0] = max(results[0], t[0])
            results[1] = max(results[1], t[1])
            results[2] = max(results[2], t[2])
        
        return results == target