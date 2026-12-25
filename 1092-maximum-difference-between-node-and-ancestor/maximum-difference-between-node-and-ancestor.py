# Brute Force Code & Optimal Code
class Solution:
    def findMaxDiff(self, root, minV, maxV):
        # base case: if the current node is None have reached the end of a root-to-leaf path return the absolute difference between the maximum and minimum values encountered along the current path.
        if root is None:
            return abs(minV - maxV)
        # update the minimum value encountered so far along the current root-to-node path compare the current node's value with the previous minimum value.
        minV = min(root.val, minV)
        # update the maximum value encountered so far along the current root-to-node path compare the current node's value with the previous maximum value.
        maxV = max(root.val, maxV)
        # recursively calculate the maximum ancestor difference in the left subtree pass the updated minimum and maximum values so the left subtree knows the values encountered from the root to the current node.
        left = self.findMaxDiff(root.left, minV, maxV)
        # recursively calculate the maximum ancestor difference in the right subtree pass the same updated minimum and maximum values to the right subtree.
        right = self.findMaxDiff(root.right, minV, maxV)
        # return the larger result from the left and right subtrees this gives the maximum ancestor difference found anywhere below the current node.
        return max(left, right)
    def maxAncestorDiff(self, root):
        # initially, the minimum and maximum values are both equal to the root's value no other nodes have been visited yet.
        minV = root.val
        maxV = root.val
        # start the recursive DFS traversal from the root.
        return self.findMaxDiff(root, minV, maxV)

# Time Complexity : O(N)
# Space Complexity : O(N)