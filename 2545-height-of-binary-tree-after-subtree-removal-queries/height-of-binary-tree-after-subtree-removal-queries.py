# Brute Force Code & Optimal Code
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def treeQueries(self, root, queries):
        # intialize the data structures level[val] stores the depth (level) of the node whose value is val
        depth = {}
        # height[val] stores the height of the subtree rooted at the node whose value is val height is measured in number of nodes 
        height = {}
        # levelmaximumheight stores the maximum subtree height amoung all nodes present at level 1 
        level_max = {}
        # levelsecondmaximumheight stores the second largest subtree height amoung all nodes at level 1 this help us determine the remaining tree height when node with the maximum subtree height at its level is removed
        level_second_max = {}
        # DFS to calculate depth and subtree heights
        def findHeight(node, current_level):
            # base case : empty node contributes height zero
            if not node:
                return 0
            # store the current node level the root starts at level zero its children are at level one and so on 
            depth[node.val] = current_level
            # recursively calculate the height of the left and right subtree so add one for the current node itself threfore : height[node] = 1 + max(left subtree height, right subtree height)
            left_height = findHeight(node.left, current_level + 1)
            right_height = findHeight(node.right, current_level + 1)
            # Calculate current subtree height
            height[node.val] = 1 + max(left_height, right_height)
            # Initialize maximum heights for this level
            if current_level not in level_max:
                level_max[current_level] = 0
                level_second_max[current_level] = 0
            # Update maximum and second maximum heights
            if height[node.val] > level_max[current_level]:
                level_second_max[current_level] = level_max[current_level]
                level_max[current_level] = height[node.val]
            elif height[node.val] > level_second_max[current_level]:
                level_second_max[current_level] = height[node.val]
            # return answer in the same order as queries
            return height[node.val]
        # return answer in the same order as queries
        findHeight(root, 0)
        # process queries
        result = []
        for node_val in queries:
            # depth of queried node
            level_of_node = depth[node_val]
            # maximum subtree height at this level
            if height[node_val] == level_max[level_of_node]:
                remaining_height = level_second_max[level_of_node]
            else:
                remaining_height = level_max[level_of_node]
            # calculate remaining tree height in edges
            height_remaining = (level_of_node + remaining_height - 1)
            result.append(height_remaining)
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)