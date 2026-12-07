# Brute Force Code & Optimal Code
class Solution:
    def preorder(self, root, level, result):
        # base case : if the current node is None, there is no node to process at this position in the tree stop the recursive call and return to the parent node.
        if not root:
            return
        # process the current node  check whether are visiting this level for the first time len(result) represents the number of levels for which we have already stored a visible node if len(result) is smaller than the current level it means no node has been recorded for this level yet since visit the right subtree first, the current node is the rightmost node encountered at this level.
        if len(result) < level:
            # store the current node's value because it will be visible when looking at the tree from the right side.
            result.append(root.val)
        # visit the right subtree recursively visit the right child first move to the next level by increasing level by 1 visiting the right subtree first ensures that rightmost nodes are encountered before leftmost nodes at the same level.
        self.preorder(root.right, level + 1, result)
        # visit the left subtree after completely processing the right subtree recursively visit the left child again, increase the level because the child belongs to the next level of the tree if a node at this level has already been recorded during the right subtree traversal
        self.preorder(root.left, level + 1, result)
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # if the tree is empty, there are no nodes visible from the right side.
        if not root:
            return []
        # list to store the values of the rightmost node at every level of the binary tree.
        result = []
        # start the modified preorder traversal from the root the root belongs to level 1.
        self.preorder(root, 1, result)
        # return the values of the rightmost visible nodes from top to bottom.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)