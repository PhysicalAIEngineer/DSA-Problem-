# Brute Force Code & Optimal Code
class FindElements:
    def DFS(self, root: Optional[TreeNode], x: int) -> None:
        # base case : if the current node is none there is no node to recover  simply return from this recursive call.
        if root is None:
            return
        # recover the current node values  assign the recovered value x to the current node. according to the problem's recovery rules:
        # 1. root node: value = 0
        # 2. left child:  value = 2 * parent_value + 1
        # 3. right child:  value = 2 * parent_value + 2
        root.val = x
        # store the recovered values in the set because later, the find() function will use this set to determine whether a target exists in the tree.
        self.st.add(x)
        # recover the left subtree  if the current node has a left child its recovered value must be 2 * x + 1 recursively call DFS to recover the left subtree.
        self.DFS(root.left, 2 * x + 1)
        # recover the right substree  if the current node has a right child its recovered value must be 2 * x + 2 recursively call DFS to recover the right subtree.
        self.DFS(root.right, 2 * x + 2)
    def __init__(self, root: Optional[TreeNode]):
        # create an empty set to store all recovered values self.st is an instance variable, so it remains available to the find() function after construction.
        self.st = set()
        # start recovering the tree from the root according to the recovery rules, the root value must always be 0.
        self.DFS(root, 0)
    def find(self, target: int) -> bool:
        # Check whether target exists in the recovered-value set if target exists return True otherwise return False.
        return target in self.st

# Time Complexity : O(N)
# Space Complexity : O(N)