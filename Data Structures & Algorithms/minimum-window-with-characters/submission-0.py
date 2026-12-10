class Solution:
    def minWindow(self, s: str, t: str) -> str:
        required = Counter(t)  # get the freq and leetrs as keys
        window = defaultdict(int)

        have = 0
        need = len(required)

        left = 0
        min_len = float("inf")
        result = ""

        for right in range(len(s)):
            char = s[right]
            window[char] +=1

            # Check if a character's requirement is satisfied
            if char in required and window[char] == required[char]:
                have += 1

            # Shrink while the window is valid
            while have == need:

                # Record the shortest valid window
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    result = s[left:right + 1]

                # Remove the leftmost character
                window[s[left]] -= 1

                if s[left] in required and window[s[left]] < required[s[left]]:
                    have -= 1

                left += 1

        return result