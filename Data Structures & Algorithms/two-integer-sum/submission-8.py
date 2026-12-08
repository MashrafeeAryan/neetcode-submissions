class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        P: Make a dict to store seen numbers
        2. loop through nums.
        3. do val = target - current value 
        4. if val in seen:
            return the seen[val],i
        5. we add the nums val to seen with it's correspn+oding ndex
        """

        seen = defaultdict()

        for i in range(len(nums)):
            val = target-nums[i]

            if val in seen:
                return [seen[val], i]
            
            seen[nums[i]] = i
        
