class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums[i] + nums[j] = target
        # nums[j] = target - nums[j]
        seen_index = {} # stored seen
        for i, num in enumerate(nums):
            wanted = target - num
            if wanted in seen_index:
                # found match
                j = seen_index[wanted]
                return [j,i] # smaller index first
            seen_index[num] = i
        return []