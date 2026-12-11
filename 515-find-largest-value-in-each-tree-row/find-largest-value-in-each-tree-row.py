# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # list to store the maximum node value at each level.
        # 1. index  -> depth (level) of the binary tree.
        # 2. value  -> maximum node value found at that depth.
        # this means:
        # 1. depth 0 has a maximum value of 1.
        # 2. depth 1 has a maximum value of 3.
        # 3. depth 2 has a maximum value of 9.
        self.result = []
    def DFS(self, root, depth):
        # base case : if the current node is None, there is no node to process simply return without performing any operation.
        if root is None:
            return
        # check whether this is the first node we are visiting at the current depth since the root starts at depth 0, the first node at a new depth will have: depth == len(self.result)
        if depth == len(self.result):
            # add the current node's value as the initial maximum value for this depth use the current node's value because this is the first node encountered at this level.
            self.result.append(root.val)
        # otherwise, have already visited at least one node at this depth, so a maximum value already exists.
        else:
            # compare the previously stored maximum value with the current node value this ensures that self.result[depth] always stores the maximum value found at this level.
            self.result[depth] = max(self.result[depth], root.val)
        # recursive call 1: visit the left child of the current node the left child belongs to the next depth so increase depth by 1.
        self.DFS(root.left, depth + 1)
        # recursive call 2: visit the right child of the current node the right child also belongs to the next depth so increase depth by 1.
        self.DFS(root.right, depth + 1)
    def largestValues(self, root):
        # clear the result list before starting a new traversal.
        self.result.clear()
        # start DFS traversal from the root the root is considered to be at depth 0.
        self.DFS(root, 0)
        # return the list containing the maximum value from every level of the binary tree.
        return self.result

# Time Complexity : O(N)
# Space Complexity : O(N)