# Brute Force Code & Optimal Code
class Solution:
    # calculate the height of a binary tree 
    def height(self, root):
        # base case: if the current node is None, the tree is empty the height of an empty tree is 0.
        if not root:
            return 0
        # recursively calculate the height of the left subtree.
        leftH = self.height(root.left)
        # recursively calculate the height of the right subtree.
        rightH = self.height(root.right)
        # height of the current node is: 1 + maximum of the left and right subtree heights add 1 because we include the current node itself.
        return max(leftH, rightH) + 1
    # check wheater the binary tree is balanced
    def isBalanced(self, root):
        # base case: empty binary tree is always balanced.
        if not root:
            return True
        # calculate the height of the left subtree.
        leftH = self.height(root.left)
        # calculate the height of the right subtree.
        rightH = self.height(root.right)
        # binary tree is height-balanced if the difference between the left and right subtree heights is at most 1 at every node if the difference is greater than 1 the current node violates the balance condition.
        if abs(leftH - rightH) > 1:
            # tree is not balanced.
            return False
        # current node satisfies the balance condition now recursively check both subtrees both the left and right subtrees must also be balanced for the entire tree to be balanced the 'and' operator returns True only when both recursive calls return True.
        return (self.isBalanced(root.left) and self.isBalanced(root.right))

# Time Complexity : O(N)
# Space Complexity : O(N)