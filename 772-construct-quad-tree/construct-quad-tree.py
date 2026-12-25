# Brute Force Code & Optimal Code
class Solution:
    def isAllSame(self, grid, x, y, n):
        # store the value of the top-left cell of the current region compare every cell in the current n x n region against this value.
        val = grid[x][y]
        # traverse all rows belonging to the current region the row indices range from x to x + n - 1.
        for i in range(x, x + n):
            # traverse all columns belonging to the current region the column indices range from y to y + n - 1.
            for j in range(y, y + n):
                # if any cell has a different value the current region is not uniform therefore, it cannot be represented by a single leaf node in the Quad Tree.
                if grid[i][j] != val:
                    return False
        # if every cell has the same value the current region is uniform.
        return True
    def solve(self, grid, x, y, n):
        # check whether all cells in the current n x n region contain the same value.
        if self.isAllSame(grid, x, y, n):
            # if the entire region contains the same value create a leaf node.
            # node arguments:
            # 1. grid[x][y] -> value stored in this region.
            # 2. True        -> indicates that this is a leaf node.
            # since the region is uniform, no child nodes are needed.
            return Node(grid[x][y], True)
        else:
            # if the region contains different values it cannot be represented by a single leaf node therefore, create an internal Quad Tree node its value is set to 1 as required by the problem for non-leaf nodes, and isLeaf is set to False.
            root = Node(1, False)
            # divide the current n x n region into four equal subregions, each having size (n/2) x (n/2).
            # 1. top-left quadrant:
            #    starting row    = x
            #    starting column = y
            root.topLeft = self.solve(grid, x, y, n // 2)
            # 2. top-right quadrant:
            #    starting row    = x
            #    starting column = y + n/2
            root.topRight = self.solve(grid, x, y + n // 2, n // 2)
            # 3. bottom-left quadrant:
            #    starting row    = x + n/2
            #    starting column = y
            root.bottomLeft = self.solve(grid, x + n // 2, y, n // 2)
            # 4. bottom-right quadrant:
            #    starting row    = x + n/2
            #    starting column = y + n/2
            root.bottomRight = self.solve(grid, x + n // 2, y + n // 2, n // 2)
            # return the internal node after constructing all four of its child subtrees.
            return root
    def construct(self, grid):
        # start constructing the Quad Tree from the entire grid.
        # 1. x = 0 -> starting row.
        # 2. y = 0 -> starting column.
        # n    -> size of the square grid.
        # initially, the region covers the complete grid.
        return self.solve(grid, 0, 0, len(grid))

# Time Complexity : O(N)
# Space Complexity : O(N)