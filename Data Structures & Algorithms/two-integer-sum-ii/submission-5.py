class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        1. We will have two pointers right and left
        2. We see if adding both right and left adds up to target
        3. if it does not, we check if sum > target, then we move the right pointer ebcause right pointer s the greater number we just reduce it
        4. it sum < target, we move left pointer because elft issmalelst numebr we increase it
        5. we are guranteed a solution and add 1 to the final answer of indexes because it is 1-indexed
        """

        left = 0
        right = len(numbers)-1

        while left < right:

            sum = numbers[left] + numbers[right]

            if sum < target:
                left+=1
            elif sum > target:
                right-=1
            else:
                return [left+1, right+1]
        
        