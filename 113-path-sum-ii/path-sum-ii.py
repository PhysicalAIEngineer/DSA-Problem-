# Brute Force Code & Optimal Code
class Solution:
    # collect all valid root to leaf paths
    def collectPaths(self, root, curr, temp, result):
        # base case: if the current node is None, there is no node to process, so return immediately.
        if not root:
            return
        # add the current node's value to the current path temp stores the path from the root to the current node.
        temp.append(root.val)
        # check wheater the current path is valid  a valid path must satisfy BOTH conditions:
        # 1. current node must be a leaf node leaf has no left child and no right child.
        # 2. The current node value must equal curr represents the remaining sum needed after subtracting the values of previous nodes.
        if (root.left is None and root.right is None and root.val == curr):
            # found a valid root-to-leaf path append a COPY of temp to result use temp.copy() because temp will be modified later during backtracking.
            result.append(temp.copy())
        # explore the left subtree subtract the current node's value from curr pass the remaining sum to the left child the recursive call explores every possible root-to-leaf path through the left subtree.
        self.collectPaths(root.left, curr - root.val, temp, result)
        # explore the right subtree  the current node's value is also subtracted because it is part of the path being explored.
        self.collectPaths(root.right, curr - root.val, temp, result)
        # backtrack remove the current node's value from temp this restores the path to its previous state before the current node was added this is important because the recursive call has finished exploring both subtrees now the parent can continue exploring another branch without including the current node.
        temp.pop() 
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> list[list[int]]:
        # store all valid root-to-leaf paths.
        result = []
        # temporary list representing the current root-to-current-node path during DFS.
        temp = []
        # start DFS from the root initially, the remaining sum is the complete target sum because no node has been visited yet.
        self.collectPaths(root, targetSum, temp, result)
        # return all root-to-leaf paths whose sum is equal to targetSum.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)