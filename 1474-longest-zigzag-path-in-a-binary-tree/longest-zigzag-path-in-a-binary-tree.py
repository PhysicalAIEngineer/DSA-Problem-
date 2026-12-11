# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # store the maximum ZigZag path length found anywhere in the binary tree.
        self.maxPath = 0
    # DFS : find the longest zigzag path
    def solve(self, root, left, right):
        # if the current node is None there is no node available to continue the path stop this recursive call.
        if root is None:
            return
        # update the maximum ZigZag path length found so far.
        # 1. left: represents the ZigZag path length when the previous move was to the left.
        # 2. right: represents the ZigZag path length when the previous move was to the right.
        # take the maximum of the current answer left-direction path length, and right-direction path length.
        self.maxPath = max(self.maxPath, left, right)
        # move the left child : if move from the current node to its left child the next move must be to the right to maintain the zigzag pattern.
        # 1. right + 1: extend the previous right-ending zigzag path by taking a left edge.
        # 2. 0 : reset the other directional length because cannot continue the previous left ending path after taking another left move pass the updated directional lengths to the
        # recursive call for the left child.
        self.solve(root.left, right + 1, 0)
        # move to the right child  if move from the current node to its right child the next move must be to the left to maintain the zigzag pattern.
        # 1. 0: reset the left-direction length because cannot continue the previous right ending path after taking another right move.
        # 2. left + 1: extend the previous LEFT-ending zigzag path by taking a right edge.
        # pass the updated directional lengths to the recursive call for the right child.
        self.solve(root.right, 0, left + 1)
    def longestZigZag(self, root):
        # reset the maximum answer to 0.
        self.maxPath = 0
        # start DFS from the root initially, no edge has been traversed therefore, both directional path lengths are 0.
        self.solve(root, 0, 0)
        # return the longest zigzag path length found.
        return self.maxPath

# Time Complexity : O(N)
# Space Complexity : O(N)
