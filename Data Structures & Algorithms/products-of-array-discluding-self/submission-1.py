class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #sliding window
        # lookups for left and right (aka prefix/suffix?
        prefixes = [0] * len(nums)
        suffixes = [0] * len(nums)
        prefixes[0] = nums[0]
        for i in range(1, len(nums)):
            prefixes[i] = nums[i] * prefixes[i-1]
        suffixes[len(nums)-1] = nums[len(nums)-1]
        for i in range(len(nums)-2, -1, -1):
            suffixes[i] = nums[i] * suffixes[i+1]
        result = []
        for i in range(len(nums)):
            if i == 0:
                leftprefix = 1
            else:
                leftprefix = prefixes[i-1]
            if i == len(nums)-1:
                rightprefix = 1
            else:
                rightprefix = suffixes[i+1]
            result.append(leftprefix * rightprefix)
        return result