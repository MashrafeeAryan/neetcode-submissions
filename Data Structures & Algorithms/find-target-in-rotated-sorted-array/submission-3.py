class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        1. We rotate it certain amounts we an easily use bianrys earch for min
        2. 
        """

        l = 0
        r = len(nums)-1

        while l < r:
            mid = (l+r)//2

            if nums[mid] > nums[r]:
                l = mid +1
            else:
                r = mid
        # gives index of where the sorted array starts
        pivot = l

        if nums[pivot] <= target <= nums[-1]:
            l = pivot
            r = len(nums) - 1
        else:
            l = 0
            r = pivot - 1
        
        while l <= r:
            mid = (l+r)//2

            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                r = mid - 1
            else: 
                l = mid + 1
        return -1