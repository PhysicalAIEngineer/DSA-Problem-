# Brute Force Code & Optimal Code
class Solution:
    def reverseSubmatrix(self, grid: List[List[int]], x: int, y: int, k: int) -> List[List[int]]:
        # initialize the top pointer at the first row of the selected square submatrix.
        top = x
        # initialize the bottom pointer at the last row of the selected square submatrix.
        bottom = x + k - 1
        # continue swapping rows until the two pointers meet or cross each other.
        while top < bottom:
            # traverse all columns belonging to the submatrix.
            for j in range(y, y + k):
                # swap the elements in the top and bottom rows at the same column.
                grid[top][j], grid[bottom][j] = grid[bottom][j], grid[top][j]
            # move the top pointer one row downward.
            top += 1
            # move the bottom pointer one row upward.
            bottom -= 1
        # return the modified grid.
        return grid

# Time Complexity : O(N)
# Space Complexity : O(N)