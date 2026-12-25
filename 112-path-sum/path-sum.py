# Brute Force Code & Optimal Code
class Solution:
    def pathsum(self, root, targetsum, current):
        # base case if the current node is None, there is no path through this node therefore, return False.
        if not root:
            return False
        # check wheater the current node is a leaf
        # 1. No left child.
        # 2. No right child.
        # only consider a path valid when it reaches a leaf node and its total sum equals targetsum.
        if not root.left and not root.right:
            # add the current leaf node's value to the sum accumulated from all previous nodes if the total equals targetsum found a valid root-to-leaf path otherwise, this path is not valid.
            return (current + root.val) == targetsum
        # explore the left subtree include the current node's value in the accumulated sum recursively check whether the left subtree contains a root-to-leaf path with the target sum.
        left_subtree = self.pathsum(root.left, targetsum, current + root.val)
        # explore the right subtree similarly, explore the right subtree pass the updated sum because the current node is also part of this root-to-leaf path.
        right_subtree = self.pathsum(root.right, targetsum, current + root.val)
        # combine both results  if either the left subtree or the right subtree contains a valid root-to-leaf path, return True.
        # True  -> if left_subtree or right_subtree is True.
        # False -> if both left_subtree and right_subtree are False.
        return left_subtree or right_subtree
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        # start DFS from the root initially, the accumulated sum is 0 because no node has been visited yet return True if at least one root-to-leaf path has a sum equal to targetSum.
        return self.pathsum(root, targetSum, 0)

# Time Complexity : O(N)
# Space Complexity : O(N)