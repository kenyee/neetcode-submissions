class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # needs a sliding window
        # needs hashmap w/ counts - nope..only need to track max freq
        # maximize count of single character in a window
        left = 0
        right = 0
        maxfreq = 0
        maxwidth = 0
        counts = {}
        while right < len(s):
            right_char = s[right]
            window_len = right - left + 1
            counts[right_char] = counts.get(right_char, 0) + 1
            maxfreq = max(maxfreq, counts[right_char])
            if window_len - maxfreq > k:
                # shrink window from left
                counts[s[left]] -= 1
                left += 1
                
            window_len = right - left + 1
            maxwidth = max(maxwidth, window_len)
            right += 1
        return maxwidth
