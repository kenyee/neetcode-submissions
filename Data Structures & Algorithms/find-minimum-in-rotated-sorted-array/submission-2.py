class Solution:
    def findMin(self, nums: List[int]) -> int:
        # binary search for min; O(log n)
        left = 0
        right = len(nums)-1
        minvalue = float('inf')
        while left <= right:
            idx = (left+right)//2
            minvalue = min(minvalue, nums[idx])
            if nums[idx] > nums[right]:
                left = idx+1
            else:
                right = idx-1
        return minvalue
        