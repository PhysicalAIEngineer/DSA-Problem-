# Brute Force Code & Optimal Code
class Solution:
    def inorderTraversal(self, root):
        # list to store the inorder traversal of the binary tree inorder traversal follows this order: left subtree -> root -> right subtree
        result = []
        # start traversal from the root node.
        curr = root
        # variable to store the inorder predecessor the inorder predecessor is the rightmost node in the current node's left subtree.
        pre = None
        # continue traversal until there are no more nodes left to process.
        while curr is not None:
            # case 1: if the current node does not have a left child there is no left subtree to process therefore, we can directly visit the current node.
            if curr.left is None:
                # add the current node's value to the result this follows the ROOT part of inorder traversal because its left subtree has already been processed.
                result.append(curr.val)
                # move to the right subtree this may be the original right child or a temporary thread pointing back to an ancestor.
                curr = curr.right
            # case 2: if the current node has a left child must process its entire left subtree first.
            else:
                # start from the left child of the current node.
                pre = curr.left
                # find the rightmost node in the current node left subtree this node is the inorder predecessor of curr keep moving right until:
                # 1. reach a node whose right pointer is none
                # 2. reach a node whose right pointer already points to curr.
                while pre.right is not None:
                    pre = pre.right
                # create a temporary thread from the inorder predecessor back to the current node this allows us to return to curr after processing its left subtree without using a stack or recursion.
                pre.right = curr
                # store the current node temporarily need this reference because  are about to move curr to its left child, and then remove the original left link.
                temp = curr
                # move to the left subtree to process it first.
                curr = curr.left
                # remove the original left link from the current node this is specific to this implementation it prevents revisiting the same left subtree when return through the temporary thread.
                temp.left = None
        # return the values in inorder traversal order.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)