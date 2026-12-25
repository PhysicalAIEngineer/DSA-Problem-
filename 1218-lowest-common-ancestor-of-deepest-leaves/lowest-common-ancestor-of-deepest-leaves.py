# Brute Force Code & Optimal Code
class Solution:
    def solve(self, root):
        # base case: if the current node is None, its subtree is empty.
        # return a pair containing:
        # 1. 0      -> height of the empty subtree.
        # 2. None   -> there is no LCA node in an empty subtree.
        if root is None:
            return (0, None)
        # recursively solve the left subtree.
        # left[0] -> height of the left subtree.
        # left[1] -> LCA of the deepest leaves in the left subtree.
        left = self.solve(root.left)
        # recursively solve the right subtree.
        # right[0] -> height of the right subtree.
        # right[1] -> LCA of the deepest leaves in the right subtree.
        right = self.solve(root.right)
        # case 1: if the left and right subtree heights are equal the deepest leaves exist at the same depth in both subtrees therefore, the current node is the lowest common ancestor of all the deepest leaves.
        # return:
        # - height = left subtree height + 1
        # - LCA = current node
        if left[0] == right[0]:
            return (left[0] + 1, root)
        # Case 2:
        # if the left subtree is taller than the right subtree the deepest leaves can only be in the left subtree. therefore, the LCA of the deepest leaves is already determined by the left subtree.
        # return:
        # - height = left subtree height + 1
        # - LCA = left subtree's LCA
        elif left[0] > right[0]:
            return (left[0] + 1, left[1])
        # Case 3:
        # if the right subtree is taller than the left subtree the deepest leaves can only be in the right subtree therefore, the LCA of the deepest leaves is already determined by the right subtree.
        # return:
        # - height = right subtree height + 1
        # - LCA = right subtree's LCA
        else:
            return (right[0] + 1, right[1])
    def lcaDeepestLeaves(self, root):
        # start the recursive DFS traversal from the root (height of the tree, LCA of the deepest leaves) only need the second value, which is the TreeNode representing the lowest common ancestor.
        return self.solve(root)[1]

# Time Complexity : O(N)
# Space Complexity : O(N)