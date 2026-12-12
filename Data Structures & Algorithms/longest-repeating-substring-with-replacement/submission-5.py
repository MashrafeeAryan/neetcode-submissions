class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        What if we keep a freq of the letters in a window

        """

        l = 0
        freq = defaultdict(int)
        maxLen = 0
        for r in range(len(s)):
            freq[s[r]]+=1
            replacements = (r-l+1)-max(freq.values())

            while replacements >k:
                freq[s[l]]-=1
                l+=1
                replacements = (r-l+1)-max(freq.values())

            maxLen = max(maxLen, r-l+1)
        return maxLen


