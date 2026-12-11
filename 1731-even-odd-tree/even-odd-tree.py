# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # list to store the previously visited node value at every level of the binary tree.
        # 1. index  -> Level number.
        # 2. value  -> Previously visited node value at that level.
        # this means:
        # a. level 0: Previously visited value was 9.
        # b. level 1: Previously visited value was 4.
        # c. level 2: Previously visited value was 11.
        # use this list to compare consecutive node values belonging to the same level.
        self.levelPrev = []
    def solve(self, root, level):
        # base case : if the current node is None, there is no node that violates the even-odd Tree conditions therefore, this recursive branch is valid.
        if root is None:
            return True
        # check the parity of the current node at an even level (0, 2, 4, ...) every node must contain an odd value therefore, an even value at an even level is invalid at an odd level (1, 3, 5, ...) every node must contain an even value. therefore, an odd value at an odd level is invalid.
        if ((level % 2 == 0 and root.val % 2 == 0) or (level % 2 != 0 and root.val % 2 != 0)):
            # current node violates the required parity rule hence, the binary tree is not an even-odd Tree.
            return False
        # initialize the previous values for this level check whether the current level already has an entry in the levelPrev list if level >= len(self.levelPrev), this means have reached a level that has not been visited before.
        if level >= len(self.levelPrev):
            # create a new entry for this level initialize it to 0 because no previous node value has been stored for this level yet.
            self.levelPrev.append(0)
        # check the order of values at this level if the stored value is not 0, it means that have already visited another node at this level therefore must compare the current node value with the previously visited node value.
        if self.levelPrev[level] != 0:
            # 1. even level :  values must be strictly increasing from left to right. therefore, the current value must be greater than the previously visited value if root.val <= previous value, the condition fails.
            # 2. odd level : values must be strictly decreasing from left to right therefore, the current value must be smaller than the previously visited value if root.val >= previous value, the condition fails.
            if ((level % 2 == 0 and root.val <= self.levelPrev[level]) or (level % 2 != 0 and root.val >= self.levelPrev[level])):
                # current node violates the required ordering hence, the binary tree is invalid.
                return False
        # update the previous values store the current node value as the previous value for this level when DFS visits the next node at the same level it will compare that node's value with this value.
        self.levelPrev[level] = root.val
        # check the left and right subtrees first, recursively validate the left subtree the left child belongs to the next level so increase the level by 1 if the left subtree is invalid, the entire tree is invalid and the right subtree does not need checking if the left subtree is valid, continue by checking the right subtree.
        return (self.solve(root.left, level + 1) and self.solve(root.right, level + 1))
    def isEvenOddTree(self, root):
        # reset the previous-value list before processing a new binary tree.
        self.levelPrev = []
        # start DFS traversal from the root node the root is considered to be at level 0 which is an even-numbered level.
        return self.solve(root, 0)

# Time Complexity : O(N)
# Space Complexity : O(N)