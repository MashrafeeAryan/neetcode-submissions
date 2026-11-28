class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # We use two pointers we can try out various combinations
        """
        1. left and right pointer
        2. we keep a largest volume vairbale to track
        3. we loop through
        4. we try left and right 
        5. calculate the area by right-left * smallest height
        6. we then move the mslalest height

        """

        left = 0
        right = len(heights)-1
        maxArea = 0

        while left < right:

            if heights[left] < heights[right]:
                area = (right-left) * heights[left]
                maxArea = max(maxArea, area)
                left+=1
            else:
                area = (right-left) * heights[right]
                maxArea = max(maxArea, area)
                right-=1

            
        
        return maxArea
            