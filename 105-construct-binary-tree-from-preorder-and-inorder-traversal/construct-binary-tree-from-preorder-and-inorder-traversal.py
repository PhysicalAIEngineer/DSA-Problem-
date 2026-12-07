# Brute Force Code & Optimal Code
class Solution:
    def solve(self, preorder, inorder, start, end, index):
        # base case : if the current inorder range is invalid there are no nodes left to construct in this subtree.
        if start > end:
            return None
        # find the root  preorder traversal followsL root -> left subtree -> right subtree therefore, preorder[index[0]] always gives the root value of the current subtree.
        rootval = preorder[index[0]]
        # search for the current root value inside the current inorder range.
        i = start
        while i <= end:
            # stop when we find the root value in inorder.
            if inorder[i] == rootval:
                break
            # move to the next inorder position.
            i += 1
        # move the preorder pointer the current preorder element has been used to create the root of this subtree move the pointer forward so that the next recursive call can process the next preorder element.
        index[0] += 1
        # create the root node  new tree node using the current root value.
        root = TreeNode(rootval)
        # bulid the left subtree inorder traversal follows: left Subtree -> root -> right subtree therefore, all elements before the root position in the current inorder range belong to the left subtree the left subtree occupies: start to i - 1 recursively construct the left subtree.
        root.left = self.solve(preorder, inorder, start, i - 1, index)
        # bulid the right subtree all elements after the root position in inorder belong to the right subtree the right subtree occupies i + 1 to end recursively construct the right subtree.
        root.right = self.solve(preorder, inorder, i + 1, end, index)
        # return the root of the constructed subtree.
        return root
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # store the total number of nodes in the tree.
        n = len(preorder)
        # use a list to maintain the current preorder index a list allows the recursive function to update the same index across all recursive calls.
        index = [0]
        # start constructing the tree using the complete inorder range, from index 0 to n - 1.
        return self.solve(preorder, inorder, 0, n - 1, index)

# Time Complexity : O(N)
# Space Complexity : O(N)