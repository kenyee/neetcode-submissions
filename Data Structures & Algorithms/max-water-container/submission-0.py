class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        if n < 2:
            return 0
        left = 0
        right = n - 1
        max_area = 0
        while left < right:
            if heights[left] < heights[right]:
                h = heights[left]
                area = h * (right - left)
                if area > max_area:
                    max_area = area
                # Fast-forward past any bars shorter than or equal to h
                while left < right and heights[left] <= h:
                    left += 1
            else:
                h = heights[right]
                area = h * (right - left)
                if area > max_area:
                    max_area = area
                # Fast-forward past any bars shorter than or equal to h
                while left < right and heights[right] <= h:
                    right -= 1
        return max_area
