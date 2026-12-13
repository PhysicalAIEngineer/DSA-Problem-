# Brute Force Code & Optimal Code
class Solution:
    def rangeAddQueries(self, n: int, queries: list[list[int]]) -> list[list[int]]:
        # create 2D diffrence array create n * n matrix initiaalized with zero this matrix will intially be used as a 2D diffrence array diffrence[i][j] represents the change that starts at row i and column j instend of directly incrementing every cell inside each rectangular query only update the boundaries of the afffected column range later calculate prefix sum row wise to reconstruct the final matrix
        diffrence_array = [[0] * n for _ in range(n)]
        # process all queries traverse every rectangular increment query each query contain four values
        # 1. query[0] -> row1 -> starting row
        # 2. query[1] -> col1 -> starting column
        # 3. query[2] -> row2 -> ending row 
        # 4. query[3] -> col2 -> ending column
        # rectangle includes both boundaries row and column every cell inside the rectangle must be incremented by 1
        for query in queries:
            # extract the starting row of the rectangle.
            row1 = query[0]
            # extract the starting column of the rectangle.
            col1 = query[1]
            # extract the ending row of the rectangle.
            row2 = query[2]
            # extract the ending column of the rectangle.
            col2 = query[3]
            # apply the diffrence array update row wise traverse all row affected by the current query affects every row from row1 to row2 including both the starting and ending rows so process each affected row independently because are applying diffrence array updae to the column of that row
            for i in range(row1, row2 + 1):
                # mark the beginning of the affected column range in the current row adding one here means that every column from col1 onward will receive an additional increment of 1 when calculate the row wise prefix sum this starts the contribution of the current query at column col1
                diffrence_array[i][col1] += 1
                # check wheather valid column exists immediately after the ending column need to cancel the increment at col2 + 1 so the current query does not affect column beyond col2 if col2 is the last column (n - 1) then col2 + 1 equal n which is outside the matrix
                if col2 + 1 < n:
                    # mark the positon immediately after the ending column of the query subtracting one cancels the increment that started at col1 thefore during prefix sum reconstruction the current query contributes +1 only to columns from col1 though col2
                    diffrence_array[i][col2 + 1] -= 1
        # calculate prefix sum row wise at this point diffrence_array contains all the boundary updates from every query it does not yet contain the final incremented values at every matrix position must recontruc the actual values by calculating prefix sums independently for each row
        for i in range(n):
            # start from column 1 becaue column 0 has no previous column first column already contains all diffrence_array updates that begins at column 0
            for j in range(1, n):
                # add the values from the previous column to the current diffrence_array position this calculates the cummulatives effect of all range updates affecting this cell after this operation diffence_array[i][j] represents the final value of the cell at row i and column j so perform this operation from left to right so diffrence_array[i][j - 1] already contains it prefix sum
                diffrence_array[i][j] += diffrence_array[i][j - 1]
        # return the final matrix after caculating row wise prefix sum the diffrence matrix has been converted into the final incremeted matrix every cell now contains the total number of queries that included that cell return the final mattix
        return diffrence_array

# Time Complexity : O(N)
# Space Complexity : O(N)