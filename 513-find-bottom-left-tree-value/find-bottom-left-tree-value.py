# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # store the maximum depth reached so far during DFS initially, set it to -1 because the root starts at depth 0 this ensures that the root will be recognized as the first node at a new maximum depth.
        self.maxDepth = -1
        # store the value of the leftmost node found at the deepest level of the binary tree this value will be updated whenever DFS reaches a new maximum depth.
        self.bottomLeft = 0
    def solve(self, root, currDepth):
        # base case : if the current node is None, there is no node to process, so stop this recursive call.
        if root is None:
            return
        # check whether the current node is at a depth greater than the maximum depth encountered so far if this condition is true have discovered a new deepest level.
        if currDepth > self.maxDepth:
            # update the maximum depth because have reached a new deepest level.
            self.maxDepth = currDepth
            # store the current node's value as the bottom-left value DFS visits the left subtree before the right subtree therefore, the first node encountered at a new depth is always the leftmost node at that depth.
            self.bottomLeft = root.val
        # recursive call 1: visit the left subtree first the left child is one level below the current node so increase the current depth by 1.
        self.solve(root.left, currDepth + 1)
        # recursive call 2: after completing the left subtree, visit the right subtree the right child is also one level below the current node so increase the current depth by 1.
        self.solve(root.right, currDepth + 1)
    def findBottomLeftValue(self, root):
        # reset the maximum depth before starting a fresh traversal this prevents values from a previous call from affecting the current answer if the same Solution object is reused.
        self.maxDepth = -1
        # start DFS from the root node the root is considered to be at depth 0.
        self.solve(root, 0)
        # return the value of the leftmost node at the deepest level of the binary tree.
        return self.bottomLeft

# Time Complexity : O(N)
# Space Complexity : O(N)