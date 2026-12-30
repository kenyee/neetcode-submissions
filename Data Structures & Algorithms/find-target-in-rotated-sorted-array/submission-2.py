class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # binary search again but return -1 if not found
        # rotated values after sort
        left = 0
        right = len(nums)-1
        while left <= right:
            idx = (left+right)//2
            print(left, right, idx, nums[idx])
            if nums[idx] == target:
                return idx
            # 1. Left half [left..idx] is sorted
            if nums[left] <= nums[idx]:
                if nums[left] <= target < nums[idx]:
                    right = idx - 1
                else:
                    left = idx + 1
            # 2. Right half [idx..right] is sorted
            else:
                if nums[idx] < target <= nums[right]:
                    left = idx + 1
                else:
                    right = idx - 1
        return -1