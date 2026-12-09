class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        let's redo slidibg window approach of keeping track oflongest substring
        when we encounter a duplicate we reduce k by 1
        after k = 0
        we run the while loop till we remove all duplicates
        """ 

        count = {}
        left = 0
        maxLen = 0
        for right in range(len(s)):
            char = s[right]
            count[char] = count.get(char, 0) +1

            replacements = (right-left+1) - max(count.values())
            while replacements > k and left<=right:
                count[s[left]] -=1
                left+=1
                replacements = (right-left+1) - max(count.values())


            
            maxLen = max((right-left+1), maxLen)
        return maxLen