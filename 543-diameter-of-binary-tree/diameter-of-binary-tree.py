# Brute Force Code & Optimal Code
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def diameter(self, root, result):
        # base case : if the current node is none there is no subtree therefore it height is 0
        if root is None:
            return 0
        # calculate the left subtree height recusively calculate the height of the left subtree the returned value represents the maximum number of edges from root.left down to leaf
        left = self.diameter(root.left, result)
        # calculat the right subtree height recusively calculate the height of the right subtree the returned value represents the maximum number of edges from root.right doen to leaf
        right = self.diameter(root.right, result)
        # calculate diameter passing though the current node 
        # 1. from the deepest node is the left subtree to the current node
        # 2. from the current node to the deepest node in the right subtree
        # therefore : diameter through current node = left + right so, update the result[0] if this diameter is greater than maximum diameter found so 
        result[0] = max(result[0], left + right)
        # return height of current subtree the parent node needs the height of this subtree so path extending upward to the parent can use only one side of the current node: either the left subtree & right subtree , choose the taller subtree and add one for edge connecting the current node to that side this returned height will be used by the parent
        return max(left, right) + 1
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # empty binary tree has diameter zero
        if root is None:
            return 0
        # intalize the maximum diameter use list so that the recursively diameter() function can update the same result during recursion so result[0] stores the maximum diameter found so far initially no diameter has been calculated
        result = [float("-inf")]
        # start postorder DFS calculating subtree heights from the root recursively function visits the left and right subtrees before processing the current node during this traversal result[0] is continuously updated with the maximum diameter
        self.diameter(root, result)
        # return the final answers return the maximum diameter found anywhere in the binary tree
        return result[0]

# Time Complexity : O(N)
# Space Complexity : O(N)