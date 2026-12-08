# Brute Force Code & Optimal Code
from collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def replaceValueInTree(self, root: TreeNode | None) -> TreeNode | None:
        # base case : if the root is none, the binary tree is empty there are no node values to replace so return none
        if root is None:
            return root
        # create a queue to perfrom level order traversal (BFS) processe all nodes at the current level before moving the next level
        queue = deque([root])
        # create a list to store the sum of node values at every level of the original binary tree levesum[i] stores the sum of all original node values at level i
        levelsum = []
        # calculate the sum of each level perfrom BFS to calculate the sum of every level calculate all level sums before modifying any node so that preverse the original values needed for calculating cousin sums
        while queue:
            # initalize the sum of node values at the current level to 0
            currentlevelsum = 0
            # store the number of nodes currently present in the queue this represents the number of nodes belonging to the current level
            number_nodes = len(queue)
            # process every node belonging to the current level
            while number_nodes > 0:
                # remove the front from the queue
                current = queue.popleft()
                # add the current node original values to the sum of this level
                currentlevelsum += current.val
                # if the current node has left child add it to the queue it will be processed when bfs reaches the next level
                if current.left:
                    queue.append(current.left)
                # if the current node has right child add it to the queue
                if current.right:
                    queue.append(current.right)
                # decrease the number of nodes remaining to process at the current level
                number_nodes -= 1
            # after processing every node at this level store the calculated level sum
            levelsum.append(currentlevelsum)
        # update each node with its cousin sum start anohter BFS traversal to update node values resue the queue after ther first BFS has finished
        queue.append(root)
        # root node has no cousins because it is the only node at level 0 therefore replace its values with 0
        root.val = 0
        # start from level 1 because level 0 contains only the root which has already been updated levelsum[i] will gives us the original sum of the level containing the children of the currently processing nodes
        i = 1
        # continue processing nodes level by level unitil the queue becomes empty
        while queue:
            # store the number of nodes present at the current level
            number_nodes = len(queue)
            # process all nodes belonging to this level
            while number_nodes > 0:
                # remove the front node from the queue
                current = queue.popleft()
                # calculate slbling sum of the current node children if the left child exists include its original values otherwise use 0
                siblingsum = ((current.left.val if current.left else 0) + (current.right.val if current.right else 0))
                # update left child if the current node has left child calculate and assign its cousin sum
                if current.left:
                    # cousin sum = total original sum of the next level - original sum of the current node children so subtracting siblingsum removed the current node and all its sibilings from the level sum the remaining sum belongs to the cousins of the current node children
                    current.left.val = levelsum[i] - siblingsum
                    # add the left child to the queue its children will be processed during the next BFS level
                    queue.append(current.left)
                # update right child if the current node has right child calculate and assign its cousion sum
                if current.right:
                    # left and right children have the same parent therefore they have exactly the same cousins and must receive the same updated values
                    current.right.val = levelsum[i] - siblingsum
                    # add the right child to the queue so that its children can be processed during the next BFS level
                    queue.append(current.right)
                # decrease the number of nodes remaining to process at the current level
                number_nodes -= 1
            # move the next level next iteration will use the original sum stored for the next level in levelsum
            i += 1
        # return the modified binary tree
        return root

# Time Complexity : O(N)
# Space Complexity : O(N)