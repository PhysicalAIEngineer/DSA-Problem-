# Brute Force Code & Optimal Code 
class Solution:
    def solve(self, prestart: int, poststart: int, preend: int, preorder: list[int], postorder: list[int]) -> TreeNode | None:
        # base case : if the starting index of the current preorders range becomes greater than its ending index there are no node left to contruct
        if prestart > preend:
            return None
        # create root node preorder traversals follow : root -> left subtree -> right subtree therefore the first element of the current preorder range is always the root of the current subtree
        root = TreeNode(preorder[prestart])
        # if the current preorder range contains only one node that node is leaf node and has no children can return it directly without further recursion
        if prestart == preend:
            return root
        # find the left subtree root in preorder traversal follow : root -> left subtree -> right subtree therefore the element immediately after current root is the root of the left subtree
        nextnode = preorder[prestart + 1]
        # search for the left subtree root inside the current postorder range so, postorder traversal follows : left subtree -> right subtree -> root therefore all nodes belonging to the left subtree appear before the root of the current subtree
        left_subtree_root = poststart
        # continue searching until find nextnode in the current postorder range
        while postorder[left_subtree_root] != nextnode:
            left_subtree_root += 1
        # calculate left subtree size start at poststart in postorder and end at index left_subtree_root since both boundaries are inclusive the number of nodes in the left subtree is left_subtree_root - poststart + 1 store this size so that can divide the preorder and postorder ranges correctly
        num = left_subtree_root - poststart + 1
        # contruct left subtree in  preorder the current root is at prestart the left subtree starts immediately after the root prestart + 1 since the left subtree contains num nodes its final preorder index is prestart + num so in postorder the left subtree occupies poststart to left_subtree_root after recursively construct the left subtree using these corresponding preorder and postorder ranges 
        root.left = self.solve(prestart + 1, poststart, prestart + num, preorder, postorder)
        # contruct the right subtree starts immediately after the left subtree in preorder its starting preorder index is prestart + num + 1 in postorder the left subtree ends at index left_subtree_root therefore the right subtree staarts at left_subtree_root + 1 so the current subtree preorder ranges ends at preend recursively contruct the right subtree using the remaining preorder and postorder ranges
        root.right = self.solve(prestart + num + 1, left_subtree_root + 1, preend, preorder, postorder)
        # return the root after both subtrees have been constructed
        return root
    def constructFromPrePost(self, preorder: list[int], postorder: list[int]) -> TreeNode | None:
        # store the total number of nodes in the tree
        n = len(preorder)
        # start contructing the tree using the complete preorder traversal ranges (0 to n - 1) and postorder traversal ranges (0 to n - 1)
        return self.solve(0, 0, n - 1, preorder, postorder)

# Time Complexity : O(N)
# Space Complexity : O(N)