class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        1. we can maybe try a window
        2. left, right at index: 0,0
        3. we keep mvoing till we encounter a duplicate
        4. we keep remvoing from left till duplicate goes and we try again

        """
        if s == "":
            return 0
        seen = set()

        maxLen = 0

        l = 0
        for right in range(len(s)):
            if s[right] in seen:
                while s[right] in seen and l<=right:
                    seen.remove(s[l])
                    l+=1
            seen.add(s[right])
            maxLen =  max(maxLen, right - l + 1)
        
        return maxLen