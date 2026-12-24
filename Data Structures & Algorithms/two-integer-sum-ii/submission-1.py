from collections import defaultdict
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # target = i + j
        # j = target - i
        # lookup[i] = index
        num_index = defaultdict(int)
        for idx, num in enumerate(numbers):
            diff = target - num
            if diff in num_index:
                prev_index = num_index[diff]
                return [prev_index+1, idx+1]

            num_index[num] = idx
        return [0,0]
        