# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # dictionary to store the sum of node values at each level.
        # 1. key   -> level number of the binary tree.
        # 2. value -> sum of all node values present at that level.
        # this means:
        # a. level 1 has a sum of 1.
        # b. level 2 has a sum of 7.
        # c. level 3 has a sum of 16.
        self.mp = {}
    def DFS(self, root, currLevel):
        # base case : if the current node is None, there is no node to process simply return without performing any operation.
        if root is None:
            return
        # check whether the current level already exists in the dictionary if this is the first node encountered at this level initialize its sum to 0.
        if currLevel not in self.mp:
            self.mp[currLevel] = 0
        # add the current node's value to the sum of its corresponding level every node visited at the same level contributes its value to the same dictionary entry.
        self.mp[currLevel] += root.val
        # recursive call 1: visit the left child since the left child is one level below the current node increase currLevel by 1.
        self.DFS(root.left, currLevel + 1)
        # recursive call 2: visit the right child the right child is also one level below the current node so increase currLevel by 1.
        self.DFS(root.right, currLevel + 1)
    def maxLevelSum(self, root):
        # clear the dictionary before starting a new traversal.
        self.mp.clear()
        # start DFS traversal from the root node the root is considered to be at level 1.
        self.DFS(root, 1)
        # store the maximum level sum found so far initialize it to negative infinity because node values can be negative, so even the largest level sum might be a negative number.
        maxSum = float('-inf')
        # store the level number that has the maximum sum initialize it to 0; it will be updated when find the first level with a larger sum.
        result = 0
        # iterate through every level and its calculated sum.
        # 1. level -> current level number.
        # 2. sum   -> sum of all node values at that level.
        for level, sum in self.mp.items():
            # check whether the current level sum is greater than the maximum sum found so far.
            if sum > maxSum:
                # update the maximum sum.
                maxSum = sum
                # store the current level as the answer.
                result = level
        # return the level number having the maximum sum.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)