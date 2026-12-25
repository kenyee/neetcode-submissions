from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # Use a deque
        if len(nums) < k:
            return []

        max_deque = deque() # max element's index at front
        result = []
        for i in range(len(nums)):
            if max_deque and max_deque[0] <= (i-k):
                # get rid of out of window max value
                max_deque.popleft()
            while max_deque and nums[max_deque[-1]] <= nums[i]:
                # get rid of anything smaller than new number
                max_deque.pop()
            max_deque.append(i)
            if i >= (k-1):
                result.append(nums[max_deque[0]])
        return result

            
        