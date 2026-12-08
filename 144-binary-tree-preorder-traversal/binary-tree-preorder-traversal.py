# Brute Force Code & Optimal Code
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # if the binary tree is empty there are no nodes to traverse return an empty list.
        if not root:
            return []
        # create a stack to simulate recursive DFS initially, push the root node because preorder traversal always starts from the root.
        stack = [root]
        # create a list to store the preorder traversal nodes will be added in this order: root -> left subtree -> right subtree.
        result = []
        # continue processing nodes until the stack becomes empty an empty stack means there are no remaining nodes that need to be visited.
        while stack:
            # remove and retrieve the top node from the stack since a stack follows LIFO (Last In, First Out) the most recently pushed node is processed first.
            node = stack.pop()
            # visit the current node by adding its value to the preorder traversal result this represents the root step of preorder traversal.
            result.append(node.val)
            # push the right child first before the left child because the stack follows LIFO. this ensures that the right child remains below the left child in the stack and is processed after the left subtree.
            if node.right:
                stack.append(node.right)
            # push the left child after the right child since the left child is pushed last it will be popped and processed first this maintains the preorder order: root -> left -> right.
            if node.left:
                stack.append(node.left)
        # return the complete preorder traversal.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)