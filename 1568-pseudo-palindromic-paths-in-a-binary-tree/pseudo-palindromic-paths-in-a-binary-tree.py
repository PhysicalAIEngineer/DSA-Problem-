# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # stores the total number of pseudo-palindromic root-to-leaf paths found in the binary tree.
        self.result = 0
    # DFS to explore all root to leaf paths 
    def solve(self, root, temp):
        # process the current node only if it exists.
        if root is not None:
            # update the frequency of the current digit  each node contains a digit from 1 to 9 temp[i] stores how many times digit i appears in the current root-to-current-node path increment the frequency of the current node's digit.
            temp[root.val] += 1
            # check wheater the current node is a leaf node has no left child and no right child only check pseudo-palindromic conditions when reach a complete root-to-leaf path.
            if root.left is None and root.right is None:
                # count how many digits appear an odd number of times in the current path.
                oddFreq = 0
                # check the frequencies of all possible digits the problem guarantees that node values are between 1 and 9.
                for i in range(1, 10):
                    # if the frequency of digit i is odd increment the odd-frequency counter.
                    if temp[i] % 2 != 0:
                        oddFreq += 1
                # check the pseudo palindromic condition  a sequence can be rearranged into a palindrome if at most one digit has an odd frequency.
                self.result += (oddFreq <= 1)
            # explore the left subtree recursively explore the left child pass the same frequency array because the left child's path includes all digits visited so far.
            self.solve(root.left, temp)
            # explore the right subtree  recursively explore the right child after the left subtree finishes, backtracking restores temp to the current node path therefore, the right subtree starts with the correct frequency counts.
            self.solve(root.right, temp)
            # backtrack remove the current node digit from the frequency array before returning to the parent node this restores the frequency array to the state it had before visiting the current node this is important because another branch must not include digits from the current branch.
            temp[root.val] -= 1
    def pseudoPalindromicPaths(self, root: Optional[TreeNode]) -> int:
        # create a frequency array of size 10 index 0 is unused because node values range from 1 to 9 initially, every digit has frequency 0.
        temp = [0] * 10
        # start DFS from the root recursive function explores every root-to-leaf path and increments self.result for every valid path.
        self.solve(root, temp)
        # return the total number of pseudo-palindromic paths.
        return self.result

# Time Complexity : O(N)
# Space Complexity : O(N)