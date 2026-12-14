class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """ 
        wE WANT TO GO THROUGH NUMS AND STORE THE PRODUCT
        So we can have a result array and just keep storing product of elements left of current element
        then when we are done we loop from the end and keep storing product of elements of right of current element

        """
        result = [1]*len(nums)
        left = 1

        for i in range(len(nums)):
            result[i]*= left
            left*=nums[i]
        
        right = 1
        for i in range(len(nums)-1,-1,-1):
            result[i]*= right
            right*= nums[i]

        return result