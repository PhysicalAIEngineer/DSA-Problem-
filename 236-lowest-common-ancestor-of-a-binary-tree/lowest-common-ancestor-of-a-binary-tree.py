# Brute Force Code & Optimal Code
class Solution:
    def lowestCommonAncestor(self, root, p, q):
        # base case: if the current node is None reached the end of a branch without finding either p or q.
        if root is None:
            return None
        # tf the current node is either p or q found one of the two target nodes return the current node immediately there is no need to search further below it because this node itself can be the lowest common ancestor.
        if root.val == p.val or root.val == q.val:
            return root
        # recursively search for p or q in the left subtree the returned value will be:
        # - 1. treeNode if p or q is found in the left subtree.
        # - 2. none if neither target is found there.
        left = self.lowestCommonAncestor(root.left, p, q)
        # recursively search for p or q in the right subtree the returned value will be:
        # - 1. treeNode if p or q is found in the right subtree.
        # - 2. none if neither target is found there.
        right = self.lowestCommonAncestor(root.right, p, q)
        # if both left and right are not None it means one target node was found in the left subtree and the other target node was found in the right subtree therefore, the current node is their lowest common ancestor.
        if left is not None and right is not None:
            return root
        # if only one side returns a non-None node propagate that node upward to the parent if left is not None, return left otherwise, return right if both are None, this returns None.
        return left if left is not None else right

# Time Complexity : O(N)
# Space Complexity : O(N)