class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        1. convert every nums into a set
        2. loop through nums
        3. i want to find the start of the seqeunce
        4. so if current value -1 not in seen: # it means it is a start of a seqeucne
        5. we run a while loop to keep updating till we reah the end of the sequence.
        6. we keep trakc of th elongest sequence by max()

        """
        maxLen = 0
        seen = set(nums) # O(1) look up

        for i in range(len(nums)):

            if nums[i]-1 not in seen:
                length = 1
                while nums[i] + length in seen:
                    length+=1
                
                maxLen = max(maxLen, length)
        
        return maxLen