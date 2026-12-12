class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        1. we can keep a set of seen vals
        2. we can loop through nums
        3. do val = target - nums[i]
        4. if val in seen: we got our results
        5. if not we add seen.add(nums[i])


        """

        seen = defaultdict(int)

        for i in range(len(nums)):
            val = target - nums[i]
            if val in seen:
                return [seen[val], i]

            seen[nums[i]] = i
    