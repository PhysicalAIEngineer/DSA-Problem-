# Brute Force Code & Optimal Code
from collections import deque
class Solution:
    def validateBinaryTreeNodes(self, n, leftChild, rightChild):
        # dictionary to store the children of every parent node.
        # 1. key   -> parent node.
        # 2. value -> list containing its left and right children.
        # this means: node 0 has children 1 and 2 & node 1 has child 3.
        parent_to_children = {}
        # dictionary to store the parent of every child node.
        # 1. key   -> child node.
        # 2. value -> its parent node.
        # this dictionary helps us detect whether a node has more than one parent.
        child_to_parent = {}
        # process every node to build the parent-child relationships.
        for i in range(n):
            # current node is treated as the parent.
            node = i
            # get the left and right children of the current node a value of -1 means that the corresponding child does not exist.
            leftC = leftChild[i]
            rightC = rightChild[i]
            # process the left child  check whether the current node has a left child -1 means there is no left child.
            if leftC != -1:
                # if this parent does not already have an entry in parent_to_children, create an empty list.
                if node not in parent_to_children:
                    parent_to_children[node] = []
                # add the left child to the list of children belonging to the current parent.
                parent_to_children[node].append(leftC)
                # node cannot have more than one parent if leftC is already present in child_to_parent it means another node has already been assigned as its parent therefore, the given structure cannot be a valid binary tree.
                if leftC in child_to_parent:
                    return False
                # otherwise, record the parent of the left child.
                else:
                    child_to_parent[leftC] = node
            # process ther right child check whether the current node has a right child.
            if rightC != -1:
                # if this parent does not already have an entry in parent_to_children, create an empty list if the left child was already processed this entry already exists, so we reuse it.
                if node not in parent_to_children:
                    parent_to_children[node] = []
                # add the right child to the list of children belonging to the current parent.
                parent_to_children[node].append(rightC)
                # node cannot have more than one parent if rightC is already present in child_to_parent it means this child already has a parent hence, the structure is invalid.
                if rightC in child_to_parent:
                    return False
                # otherwise, record the parent of the right child.
                else:
                    child_to_parent[rightC] = node
        # find the root node initially, assume that no root has been found a valid binary tree must have exactly one root.
        root = -1
        # check every node to find the node that has no parent.
        for i in range(n):
            # if a node does not appear as a key in child_to_parent it means no parent has been assigned to this node therefore, this node is a possible root.
            if i not in child_to_parent:
                # valid binary tree must have exactly one root if root is already different from -1 another root has been found this means the structure has multiple roots and cannot form a single binary tree.
                if root != -1:
                    return False
                # otherwise, store this node as the root.
                else:
                    root = i
        # if root is still -1, no node without a parent exists this indicates that the structure has no valid root which can happen when the nodes form a cycle.
        if root == -1:
            return False
        # check connectivity using BFS create a visited array to keep track of nodes that have already been reached during BFS initially, all nodes are unvisited.
        visited = [False] * n
        # create a queue for BFS processes nodes level by level.
        que = deque()
        # initialize the count of visited nodes to 1 because we are starting from the root.
        count = 1
        # add the root node to the BFS queue.
        que.append(root)
        # mark the root as visited immediately.
        visited[root] = True
        # continue BFS until there are no more nodes to process.
        while que:
            # remove the next node from the front of the queue.
            node = que.popleft()
            # get all children of the current node if the current node has no children get(node, []) returns an empty list.
            for child in parent_to_children.get(node, []):
                # check whether this child has already been visited.
                if not visited[child]:
                    # mark the child as visited so that it is not processed again.
                    visited[child] = True
                    # increase the count of reachable nodes because we have discovered a new node.
                    count += 1
                    # add the child to the queue so that its own children can be explored later.
                    que.append(child)
        # verify that alll nodes are connected  valid binary tree must contain all n nodes and every node must be reachable from the root if count == n, all nodes were visited, so the structure forms one connected binary tree otherwise, some nodes belong to disconnected components.
        return count == n

# Time Complexity : O(N)
# Space Complexity : O(N)