class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        We just need the product of every single element except the current element
        Easiest mehtod brute force

        1. Make results array [1]*len(nums)
        2. The goal is to keep track of product of all elements to curr element's left
        3. index 0, will have product of all element to the left except itself
        4. index 1, will have product of all elements to the left exccept itself
        and so forth
        if nums = [1,2,4,6]
        [1, 1, 2, 8]
     
        """

        result = [1] * len(nums)
        left = 1
        for i in range(len(nums)):
            result[i] = left
            left*=nums[i]

        right = 1
        for i in range(len(nums)-1, -1, -1):
            result[i]*= right
            right*=nums[i]

        return result