from collections import Counter
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # step through string and keep a hashmap with the counts...remove characters when any count is > 1 and move left pointer
        char_count = {}
        max_substr_len = 0
        left = 0
        for right, c in enumerate(s):
            char_count[c] = char_count.get(c, 0) + 1
            while char_count[c] > 1:
                left_char = s[left]
                char_count[left_char] -= 1
                left += 1
            max_substr_len = max(right-left+1, max_substr_len)
        return max_substr_len

        