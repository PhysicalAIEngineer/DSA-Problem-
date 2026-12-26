# Brute Force Code & Optimal Code
class Solution:
    def deleteHelper(self, root, st, result):
        # base case: if the current node is None, there is nothing to delete return None to indicate that this child does not exist.
        if root is None:
            return None
        # recursively process the left subtree the returned value replaces the current node's left child if the left child is deleted, deleteHelper() returns None otherwise, it returns the updated left subtree's root.
        root.left = self.deleteHelper(root.left, st, result)
        # recursively process the right subtree similarly, update the current node's right child with the result returned by the recursive call.
        root.right = self.deleteHelper(root.right, st, result)
        # check whether the current node's value belongs to the set of nodes that must be deleted.
        if root.val in st:
            # if the current node must be deleted its left child becomes a new independent tree root add the left child to the result list if it exists.
            if root.left is not None:
                result.append(root.left)
            # similarly, its right child becomes another independent tree root add the right child to the result list if it exists.
            if root.right is not None:
                result.append(root.right)
            # return None to disconnect the current node from its parent since the current node is deleted, its parent must no longer point to it.
            return None
        else:
            # if the current node is not in the deletion set keep it in the tree return the current node so its parent can maintain the connection to this subtree.
            return root
    def delNodes(self, root, to_delete):
        # list stores the roots of all trees remaining after the deletion operations.
        result = []
        # convert the to_delete list into a set.
        st = set(to_delete)
        # process the entire tree using postorder DFS first, the left and right subtrees are processed then, the current node is checked for deletion returned root is not assigned here because separately handle the original root below.
        self.deleteHelper(root, st, result)
        # check whether the original root should be deleted deleteHelper() adds the children of deleted nodes to result, but it does not automatically add the original root when that root is not deleted.
        if root.val not in st:
            # if the original root survives, it is also one of the roots of the resulting forest.
            result.append(root)
        # return the roots of all resulting trees.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)