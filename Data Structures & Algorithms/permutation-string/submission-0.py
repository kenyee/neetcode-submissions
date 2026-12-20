from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # permutation of s2 in s2
        # sliding window where count of chars in window match
        counts_s1 = Counter(s1)
        s1_len = len(s1)
        counts_s2 = Counter(s2[0:s1_len])
        left = 0
        right = s1_len-1
        while right < len(s2):
            if counts_s1 == counts_s2:
                return True
            counts_s2[s2[left]] -= 1
            if counts_s2[s2[left]] == 0:
                del counts_s2[s2[left]]
            left += 1
            right += 1
            if right < len(s2):
                counts_s2[s2[right]] += 1
        return False
