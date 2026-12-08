# Brute Force Code & Optimal code
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def countnodes(self, root: optional[treenode]):
        # if the current node is none there are no nodes in this subtree
        if root is None:
            return 0
        # count the current root node then recursively count all nodes in the left subtree and all nodes in the right subtree add all three counts to get the total nunber of nodes presents in the current subtree
        return (1 + self.countnodes(root.left) + self.countnodes(root.right))
    def DFS(self, root: optional[treenode], current_node_index: int, totalnodes: int):
        # base case : if the current node is none this position does not contain as actual tree node so an empty position is valid return trur this also allow node to have missing child without automatically making the treee incomplete
        if root is None:
            return True
        # check the current node index in the array representation of binary tree the root starts at index 1 if any node has as index greater than totalnodes this means the tree is not complete
        if current_node_index > totalnodes:
            return False
        # check left and right subtree using the array representation of binary treee if the current node has index current_node_index : left child index = 2 * current_node_index and right child index = 2 * current_node_index + 1 recusively check wheater the left subtree satisfies the completeness condition the current subtree is valid only if both recursive check return true
        return (self.DFS(root.left, 2 * current_node_index, totalnodes) and self.DFS(root.right, 2 * current_node_index + 1, totalnodes))
    def isCompleteTree(self, root: TreeNode | None) -> bool:
        # first count the total number of nodes present in the binary tree
        totalnodes = self.countnodes(root)
        # start assigning indices from 1 the root node alwasys has index 1
        current_node_index = 1
        # check wheater every existing node has an index less than or equal to the total number of nodes if all nodes satisfy this condition the binary tree is complete
        return self.DFS(root, current_node_index, totalnodes)

# Time Complexity : O(N)
# Space Complexity : O(N)