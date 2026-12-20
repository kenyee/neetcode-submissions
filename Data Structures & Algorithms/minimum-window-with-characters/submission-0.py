from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        t_counts = Counter(t)
        s_counts = {}
        have, need = 0, len(t_counts) # bools to track counter matches
        shortest_str = ""
        left = 0
        
        for right in range(len(s)):
            c = s[right]
            s_counts[c] = s_counts.get(c, 0) + 1
            if s_counts[c] == t_counts[c]:
                have += 1

            # shrink left to get min string
            while have == need:
                substr = s[left:right+1]
                if not shortest_str or len(substr) < len(shortest_str):
                    shortest_str = substr
                
                left_char = s[left]
                s_counts[left_char] -= 1
                if left_char in t_counts and s_counts[left_char] < t_counts[left_char]:
                    have -= 1
                if s_counts[left_char] == 0:
                    del s_counts[left_char]
                left += 1

        return shortest_str