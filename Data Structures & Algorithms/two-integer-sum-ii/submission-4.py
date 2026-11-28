class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # we can just use left and right pointer move one based on the fact if we need to deccrease of increase our total

        left = 0
        right = len(numbers)-1

        while left < right:
            total = numbers[left]+ numbers[right]

            if total < target:
                left+=1
            
            elif total > target:
                right-=1
            else:
                return [left+1, right+1]
        
        