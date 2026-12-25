# Brute Force Code & Optimal Code
class Solution:
    def find(self, root, current):
        # base case: if the current node is None, there is no root-to-leaf path through this node therefore, return 0.
        if root is None:
            return 0
        # build the number represented by the current root-to-node path multiply the previous number by 10 to shift all existing digits one position to the left then add the current node value to append its digit.
        current = current * 10 + root.val
        # check whether the current node is a leaf node leaf node has no left child and no right child.
        if root.left is None and root.right is None:
            # reached the end of a root-to-leaf path return the complete number represented by this path.
            return current
        # recursively calculate the number represented by the root-to-leaf paths in the left subtree.
        left_num = self.find(root.left, current)
        # recursively calculate the number represented by the root-to-leaf paths in the right subtree.
        right_num = self.find(root.right, current)
        # add the results from both subtrees this gives the sum of all numbers formed by root-to-leaf paths below the current node.
        return left_num + right_num
    def sumNumbers(self, root):
        # start DFS traversal from the root initially, current = 0 because no digits have been processed yet.
        return self.find(root, 0)

# Time Complexity : O(N)
# Space Complexity : O(N)