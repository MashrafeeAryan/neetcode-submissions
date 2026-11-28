class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        #We can loop through every numer and do a tum sum from there
        results = []
        for i in range(len(nums)-2):
            
            # We should check if we are not using the same nums[i]
            if i > 0 and nums[i-1] == nums[i]:
                continue
            l = i+1

            r = len(nums)-1

            while l < r:
                total = nums[l] + nums[r] + nums[i]

                if total < 0:
                    l+=1
                elif total > 0:
                    r-=1
                else:
                    results.append([nums[i], nums[r], nums[l]])
                    l+=1
                    r-=1
                    
                    while l < r and nums[l] == nums[l-1]:
                        l+=1
                    
                    while l < r and nums[r] == nums[r+1]:
                        r-=1

        return results
