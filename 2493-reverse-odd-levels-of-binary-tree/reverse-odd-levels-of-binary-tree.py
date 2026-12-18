# Brute Force Code & Optimal Code
from collections import deque
class Solution:
    def reverseOddLevels(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # intialize the BFS queue create a queue to perform level-order traversal (Breadth-First Search) of the binary tree process all nodes level by level.
        que = deque()
        # insert the root node into the queue.
        que.append(root)
        # store the current level numbering starts from 0:
        # 1. Level 0 = root level (even)
        # 2. Level 1 = second level (odd)
        # 3. Level 2 = third level (even)
        # 4. Level 3 = fourth level (odd)
        # reverse node values only at odd-numbered levels.
        level = 0
        # perform level order traversal continue until every node has been processed.
        while que:
            # store the number of nodes currently present in the queue these nodes belong to the same tree level store this size because processing their children will add nodes belonging to the next level into the queue.
            n = len(que)
            # create a list to store all nodes belonging to the current level need these node references so that can reverse their values if the level is odd.
            levelNodes = []        
            # process all nodes at the current level  exactly n nodes after processing these nodes, the queue will contain the nodes belonging to the next level.
            for _ in range(n):
                # remove the front node from the queue BFS processes nodes in the order they were inserted into the queue.
                temp = que.popleft()
                # store the current node in levelNodes preserves the left-to-right order of nodes at the current level.
                levelNodes.append(temp)
                # if the current node has a left child insert that child into the queue.
                if temp.left:
                    # left child will be processed during the next level iteration.
                    que.append(temp.left)
                # if the current node has a right child insert that child into the queue.
                if temp.right:
                    # right child will be processed during the next level iteration.
                    que.append(temp.right)
            # reverse values at odd numbered levels  check whether the current level number is odd only these levels need their node values reversed.
            if level % 2 == 1:
                # initialize two pointers:
                # 1. l = points to the first node of this level.
                # 2. r = points to the last node of this level.
                # swap their values and move both pointers toward the center.
                l = 0
                r = len(levelNodes) - 1
                # continue swapping while the left pointer is strictly before the right pointer.
                while l < r:
                    # temporarily store the value of the node at the left pointer.
                    tempVal = levelNodes[l].val
                    # copy the value of the right node into the left node.
                    levelNodes[l].val = levelNodes[r].val
                    # put the original left node value into the right node.
                    levelNodes[r].val = tempVal
                    # move the left pointer one position forward.
                    l += 1
                    # move the right pointer one position backward.
                    r -= 1
            # move to the next level  increase the level number after processing all nodes at the current level.
            level += 1
        # return the modified tree values of the existing tree nodes directly, so no new tree needs to be constructed.
        return root

# Time Complexity : O(N)
# Space Complexity : O(N)
