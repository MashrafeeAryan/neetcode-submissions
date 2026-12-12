class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        We will just use two pointers

        """
        l = 0
        r= len(numbers)-1

        while l <=r:
            val = numbers[l] + numbers[r]

            if val == target:
                return [l+1, r+1]
            elif val > target:
                r-=1
            else:
                l+=1
            
