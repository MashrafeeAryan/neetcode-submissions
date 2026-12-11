class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        TARGET IS TO FIND MINIMUM
        THE MINimum will be first value of the start of the arrya but since it is sorted we ene d to find it
        """


        left = 0
        right = len(nums)-1

        while left < right:
            mid = (left+right)//2

            if nums[mid] < nums[right]:
                right = mid
            else: # nums[mid] > nums[right]
                left = mid + 1

        return nums[left]   