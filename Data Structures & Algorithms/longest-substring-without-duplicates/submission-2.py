class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        Maybe a sliding window with a set
        1. we have set called seen = set()
        2. we have two pointers left and right on index 0, 1
        2. we loop through s and add char to seen
        3. we keep increasing right
        3. if char in seen:
        4. our goal is to remove char from seen due to duplicate
        5. we save the length = right - left +1
        6. while char in seen: we keep reducing left
        7. we also remove s[left] from seen
        8. we return the max length
        """

        maxLen = 0
        seen = set()
        left = 0
        right = 0
        
        for char in s:
            while char in seen and left<=right:
                seen.remove(s[left])
                left+=1
            seen.add(char)

            length = right - left + 1
            maxLen = max(maxLen, length)
            right+=1
        return maxLen
