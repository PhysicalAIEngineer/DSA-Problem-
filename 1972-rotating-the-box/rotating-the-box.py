# Brute Force Code & Optimal Code
class Solution:
    # helper function to reverse a given row.
    def reverseRow(self, row):
        # initialize two pointers:
        # 1. left points to the first element.
        # 2. right points to the last element.
        left = 0
        right = len(row) - 1
        # continue swapping elements until both pointers meet.
        while left < right:
            # store the left element temporarily.
            temp = row[left]
            # move the right element to the left position.
            row[left] = row[right]
            # move the original left element to the right position.
            row[right] = temp
            # move the left pointer one position forward.
            left += 1
            # move the right pointer one position backward.
            right -= 1
    def rotateTheBox(self, box: List[List[str]]) -> List[List[str]]:
        # number of rows in the original box.
        m = len(box)
        # number of columns in the original box.
        n = len(box[0])
        # create a new result matrix with swapped dimensions.
        # 1. original dimensions: m x n
        # 2. rotated dimensions:  n x m
        # initially, fill every position with an empty cell ('.').
        result = [['.'] * m for _ in range(n)]
        # traverse every position in the transposed matrix.
        for i in range(n):
            for j in range(m):
                # transpose the original matrix:
                # 1. original position: box[j][i]
                # 2. new position:      result[i][j]
                # swaps the row and column indices.
                result[i][j] = box[j][i]
        # transposing and then reversing every row produces a 90-degree clockwise rotation.
        for i in range(n):
            # reverse the current row of the result matrix.
            self.reverseRow(result[i])
        # apply gravity Process each column of the rotated matrix separately.
        for j in range(m):
            # spaceBottomRow represents the lowest available position where a stone ('#') can fall.
            spaceBottomRow = n - 1
            # traverse the current column from bottom to top.
            for i in range(n - 1, -1, -1):
                # if the current cell contains an obstacle ('*') stones cannot pass through this obstacle.
                if result[i][j] == '*':
                    # next available position must be immediately above this obstacle.
                    spaceBottomRow = i - 1
                    # move to the next cell above the obstacle.
                    continue
                # if the current cell contains a stone ('#') move that stone to the lowest available position.
                if result[i][j] == '#':
                    # Remove the stone from its current position this position becomes empty.
                    result[i][j] = '.'
                    # place the stone at the lowest available position.
                    result[spaceBottomRow][j] = '#'
                    # next stone must be placed one row above.
                    spaceBottomRow -= 1
        # return the rotated matrix after applying gravity.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)