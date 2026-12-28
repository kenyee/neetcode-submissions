class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # Stores (earliest_index_this_height_can_reach_left, height)
        max_area = 0

        for idx, h in enumerate(heights):
            start = idx
            while stack and stack[-1][1] > h:
                prev_start, prev_h = stack.pop()
                max_area = max(max_area, prev_h * (idx - prev_start))
                # Because prev_h was taller than h, current h can extend all the way back to prev_start!
                start = prev_start
            stack.append((start, h))

        # Clean up remaining bars that stretched all the way to len(heights)
        for start, h in stack:
            max_area = max(max_area, h * (len(heights) - start))

        return max_area
