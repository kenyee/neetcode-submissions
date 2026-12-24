class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n
        
        # 1. Forward pass: store prefix products directly in result
        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix *= nums[i]
            
        # 2. Backward pass: multiply by running suffix product on the fly
        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]
        return result