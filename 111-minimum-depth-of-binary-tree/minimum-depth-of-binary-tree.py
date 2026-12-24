# Brute Force Code & Optimal Code
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        # base case : empty tree if the current node is none, there is no node and therefore no root to leaf path return zero because the depth of an empty tree is zero
        if root is None:
            return 0
        # base case : leaf node is node that has no left child & no right child since the current node itself is lead the minimum depth from this node to a leaf is 1 return 1 because the current node count as one level 
        if root.left is None and root.right is None:
            return 1
        # calculate the left subtree depth recursively calculate the minimum depth of the left subtree 
        # 1. if the left child exists : call mindepth() recusively on root.left
        # 2. if the left child does not exist assign infinity
        # use infinity instend of 0 because a missing subtree must not be selected as the minimum path the minimum depth must lead to actual leaf node
        left = self.minDepth(root.left) if root.left else float("inf")
        # calculate the right subtree depth recursively calculate the minimum depth of the right subtree
        # 1. if the right child exists : call mindepth() recusively on root.right
        # 2. if right child does not exists assign infinity
        # this ensures that missing right subtree is never incorrectly treated as shorters path
        right = self.minDepth(root.right) if root.right else float("inf")
        # return the minimum depth find the smaller depth between the left and right subtree add one to include the current root node thefore : minimum depth = 1 + min(left subtree depth, right subtree depth)
        return 1 + min(left, right)

# Time Complexity : O(N)
# Space Complexity : O(N)