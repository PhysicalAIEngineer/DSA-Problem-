# Brute Force Code & Optimal Code
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# recursive function to convert a binary tree into a string 
# 1. root : current node of the binary tree
# 2. returns : string representation of the subtree rooted at root
class Solution:
    def tree2str(self, root: Optional[TreeNode]) -> str:
        # base case : if the current node is none it means there is no node at this position in the binary tree return an empty string becaue there is no value to represent
        if not root:
            return ""
        # convert the current node interger values into string this value becomes the begining of the string this value becomes the beginning of the string representation for the current subtree
        result = str(root.val)
        # recursively convert the left subtree into a string this recursive call process all nodes in the left subtree and return their complete string representation if the left child does not exist the recurive function return empty string
        left_subtree_string = self.tree2str(root.left)
        # recursively convert the right subtree into a string this recursive call process all nodes in the right subtree and return their complete string representation if the right child does not exits the recurive function return an empty string
        right_subtee_string = self.tree2str(root.right)
        # case 1: current node is leaf node has neighter left child nor right child therefore no parentheses are required 
        if not root.left and not root.right:
            return result
        # case 2: current node has left child but does not have right child that must include the left subtree inside parentheses there is no need to add empty parentheses for the missing right child becaue the left child is already represented 
        if not root.right:
            return result + "(" + left_subtree_string + ")"
        # case 3: current node has right child but does not have a left child in this situation must add empty parentheses "()" to represents the missing left child this is important because the right subtree must from left subtree
        if not root.left:
            return result + "()" + "(" + right_subtee_string + ")"
        # case 4: current node has both left and right children include the left subtree inside the first pair of parentheses and right subtree inside the second pair
        return result  + "(" + left_subtree_string + ")" + "(" + right_subtee_string + ")"

# Time Complexity : O(N)
# Space Complexity : O(N)