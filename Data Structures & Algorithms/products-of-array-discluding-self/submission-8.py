class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        1. we keep a results empty array
        2. loop through nums and keep adding to the result the product of everything to th eleft of  urrent element
        3. loop through nums again from the end and keep adding ot the results the rpoduct of everything to the right of current element

        """

        result = [1]* len(nums)
        left = 1
        for i in range(len(nums)):
            result[i] = left
            left*= nums[i]
        

        right = 1
        for i in range(len(nums)-1, -1, -1):
            result[i] *= right
            right *= nums[i]
        
        return result