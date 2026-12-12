class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        """
        We dont want each charaxter to appear in another window
        BUt what is the conditin to stop the windwls
        """

        freq = Counter(s)

        seen = set()

        l = 0
        length = []

        for right in range(len(s)):
            seen.add(s[right])
            freq[s[right]]-=1

            if freq[s[right]] == 0:
                seen.remove(s[right])
            
            if not seen:
                length.append(right-l+1)
                l = right+1
        return length
