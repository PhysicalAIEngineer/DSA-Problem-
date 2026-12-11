# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # store the maximum width of the binary tree initialize it to 1 because a non-empty binary tree always has at least one node at the root level.
        self.maxWidth = 1
    # DFS : calculate the width of each level 
    def DFS(self, root, d, level, arr, maxWidth):
        # if the current node is None there is no actual node at this position stop this recursive call.
        if root is None:
            return
        # store the first node position at each level check whether this is the first node being visited at the current level since DFS visits the left subtree before the right subtree, the first node visited at each level is its leftmost existing node store its virtual position in arr[level].
        if level == len(arr):
            arr.append(d)
        # calculate the width of the current level if a position is already stored for this level it means we have visited at least one node at this level before so, calculate the width between the current node and the first node visited at this level.
        # 1. width = current node position - First node position + 1 update the maximum width if the current level has a greater width.
        else:
            maxWidth[0] = max(maxWidth[0], d - arr[level] + 1)
        # recursively visit the left child  assign virtual positions using the array representation of a binary tree if the current node has position d: left child position = 2 * d + 1 move to the left child and increase the level by 1.
        self.DFS(root.left, 2 * d + 1, level + 1, arr, maxWidth)
        # recursively visit the right child  for a node at position d: right child position = 2 * d + 2 move to the right child and increase the level by 1.
        self.DFS(root.right, 2 * d + 2, level + 1, arr, maxWidth)
    def widthOfBinaryTree(self, root):
        # if the binary tree is empty its maximum width is 0.
        if root is None:
            return 0
        # create a list to store the maximum width 
        maxWidth = [1]
        # Create a list where arr[level] stores the virtual position of the first (leftmost) node visited at that level this helps calculate the width of every level.
        arr = []
        # start DFS from the root node.
        # initial values: root position = 0 & root level    = 0
        self.DFS(root, 0, 0, arr, maxWidth)
        # return the maximum width found across all levels.
        return maxWidth[0]

# Time Complexity : O(N)
# Space Complexity : O(N)