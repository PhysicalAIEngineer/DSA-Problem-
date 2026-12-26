# Brute Force Code & Optimal Code
class Solution:
    def createBinaryTree(self, descriptions):
        # dictionary to store TreeNode objects.
        # mp[val] = TreeNode(val)
        # this ensures that each node value corresponds to exactly one TreeNode object.
        mp = {}
        # set to store all node values that appear as children node that appears as a child cannot be the root of the final binary tree.
        childSet = set()
        # process every description each description contains three values: [parent, child, isLeft]
        # 1. parent -> value of the parent node.
        # 2. child  -> value of the child node.
        # 3. isLeft -> 1 means left child, 0 means right child.
        for vec in descriptions:
            # extract the parent node's value.
            parent = vec[0]
            # extract the child node's value.
            child = vec[1]
            # determine whether the child should be attached to the left or right of its parent.
            isLeft = vec[2]
            # check whether the parent node has already been created if it does not exist in the dictionary create a new TreeNode and store it.
            if parent not in mp:
                mp[parent] = TreeNode(parent)
            # check whether the child node has already been created child might later appear as a parent in another description, so reuse the same node.
            if child not in mp:
                mp[child] = TreeNode(child)
            # attach the child node to the correct position of the parent node.
            if isLeft == 1:
                # if isLeft is 1, attach the child as the parent's left child.
                mp[parent].left = mp[child]
            else:
                # if isLeft is 0, attach the child as the parent's right child.
                mp[parent].right = mp[child]
            # record this child value in childset every node appearing in childSet has a parent so it cannot be the root of the tree.
            childSet.add(child)
        # find the root of the binary tree the root is the only node that never appears as a child in any description iterate through the descriptions and check whether each parent value is absent from childSet.
        for vec in descriptions:
            # extract the parent value.
            parent = vec[0]
            # if this parent never appeared as a child it must be the root node.
            if parent not in childSet:
                # return the already-created TreeNode corresponding to the root value.
                return mp[parent]
        # if no root is found, return None under the problem's valid-input constraints a valid root will always exist.
        return None
               
# Time Complexity : O(N)
# Space Complexity : O(N)