class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 0 = i + j + k
        # i + j = -k
        # i = -j + -k
        # -i = j + k
        nums.sort()
        results = []
        n = len(nums)
        if n < 3 or nums[0] > 0:
            return results
        idx = 0
        while idx < (n-2) and nums[idx] <= 0:
            left = idx + 1
            right = n - 1
            while left < right:
                rightsum = nums[right] + nums[left]
                if rightsum == -nums[idx]:
                    results.append([nums[idx], nums[left], nums[right]])
                    right -= 1
                    left += 1
                    while left < right and right < n-1 and nums[right] == nums[right+1]:
                        right -= 1
                        
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
                elif rightsum > -nums[idx]:
                    right -= 1
                elif rightsum < -nums[idx]:
                    left += 1
            idx += 1
            # skip dups
            while idx < n and nums[idx] == nums[idx-1]:
                idx += 1
        return results