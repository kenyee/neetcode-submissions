class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return len(nums)
        unique_nums = set(nums)
        max_seq = 1
        for num in unique_nums:
            if (num - 1) not in unique_nums: # beginning of seq
                seq = 1
                while (num+seq) in unique_nums:
                    seq += 1
                    max_seq = max(max_seq, seq)
        return max_seq