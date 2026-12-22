from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # anagrams = all strings that have the same freq
        sorted_strlist = defaultdict(list)
        for string in strs:
            sorted_chars = "".join(sorted(string))
            sorted_strlist[sorted_chars].append(string)
        return list(sorted_strlist.values())
        