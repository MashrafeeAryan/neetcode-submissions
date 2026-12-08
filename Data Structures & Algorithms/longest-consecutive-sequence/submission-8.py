class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        We are finding the longest squence length without sorting it
        1. we have a set called seen(). We just convert nums to set() for O(1) lookup
        2. we loop through nums.
        3. we add a while loop inside that loop to see if current number is start of a sequence or not.
        4. we check in the while loop if currentVal-1 is in seen. and keep doing that till we find the start
        5. after we find the start, we hjave another while loop that does currentVal+1 till we reach the end of seqeunce
        6. after our main for loop ends we return the max len

        """
        maxLen = 0

        nums_set = set(nums)

        for num in nums_set:

            # We want to go back till we find a number that is start of sequence
            if (num-1) not in nums_set:
                length = 1
                while (num+length) in nums_set:
                    length+=1
                maxLen = max(maxLen, length)
        
        return maxLen