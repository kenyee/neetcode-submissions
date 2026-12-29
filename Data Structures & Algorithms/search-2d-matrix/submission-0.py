class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        cols = len(matrix[0])
        rows = len(matrix)
        n = rows * cols
        right = n-1
        while left <= right:
            idx = (left+right)//2
            row = idx // cols
            col = idx % cols
            if matrix[row][col] == target:
                return True
            if matrix[row][col] > target:
                right = idx-1
            else:
                left = idx+1
        return False