class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        idx_stack = []
        n = len(temperatures)
        result = [0] * n
        for i in range(n):
            while idx_stack and temperatures[i] > temperatures[idx_stack[-1]]:
                # update indexes that have lower temps
                prev_idx = idx_stack.pop()
                result[prev_idx] = i - prev_idx
            idx_stack.append(i)
        return result

        