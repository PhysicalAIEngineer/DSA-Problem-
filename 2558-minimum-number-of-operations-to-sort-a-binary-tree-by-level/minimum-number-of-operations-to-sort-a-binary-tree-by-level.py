# Brute Force Code & Optimal Code
class Solution:
    # helper function : count minimum swaps to sort an array 
    def countMinSwapsToSort(self, vec: list[int]) -> int:
        # intalize the swap counter  store the total number of swaps performed to sort the given array.
        swaps = 0
        # create a sorted copy of the array create a copy of the original array do not want to sort vec directly because will use vec to perform the actual swaps.
        sortedVec = vec.copy()
        # sort the copied array in ascending order sortedVec[i] represents the value that should ideally be present at index i after sorting.
        sortedVec.sort()
        # create value to index hash map 
        # 1. key   = element value
        # 2. value = current index of that element in vec
        # this allows us to quickly find the current position of the value that belongs at a particular sorted position this implementation assumes all elements are unique.
        mp = {}
        # traverse the original array.
        for i in range(len(vec)):
            # store the current index of vec[i].
            mp[vec[i]] = i
        # place every element at its correct position  traverse every index of the original array.
        for i in range(len(vec)):
            # check whether the current element is already equal to the element that should be present at this index in the sorted array.
            if vec[i] == sortedVec[i]:
                # current element is already at its correct sorted position therefore, no swap is required.
                continue
            # find the correct element current index  the element sortedVec[i] should be placed at index i use the dictionary to find the current index where this required element is located.
            currIdx = mp[sortedVec[i]]
            # update the hash map before swapping  the element currently at index i is vec[i] after swapping vec[i] and vec[currIdx] the current element vec[i] will move to currIdx therefore, update its position in the map.
            mp[vec[i]] = currIdx
            # element currently at currIdx is the required element sortedVec[i] after swapping, this element will move to index i therefore, update its position in the map.
            mp[vec[currIdx]] = i
            # perform the swap  the element at the current index i with the element at its correct index currIdx. after this operation vec[i] will contain sortedVec[i].
            vec[i], vec[currIdx] = vec[currIdx], vec[i]
            # increase the swap counter because one swap has been performed.
            swaps += 1
        # return the minimum swap count total number of swaps required to sort the array.
        return swaps
    def minimumOperations(self, root: Optional[TreeNode]) -> int:
        # create a queue for level-order traversal of the binary tree.
        que = deque()
        # insert the root node into the queue.
        que.append(root)
        # store the total number of swaps required across all levels of the binary tree.
        result = 0
        # perform level order traversal Continue until every node has been processed.
        while que:
            # store the number of nodes currently present in the queue all these nodes belong to the same tree level.
            n = len(que)
            # create an array to store the values of all nodes at the current level.
            vec = []
            # collect all values at the current level process exactly n nodes so that collect only the values belonging to this level.
            for _ in range(n):
                # remove the front node from the queue BFS processes nodes from left to right.
                temp = que.popleft()
                # add the current node's value to  vec will contain the level's values in their original left-to-right order.
                vec.append(temp.val)
                # if the current node has a left child add it to the queue It will be processed at the next level.
                if temp.left:
                    que.append(temp.left)
                # if the current node has a right child add it to the queue it will also be processed at the next level.
                if temp.right:
                    que.append(temp.right)
            # count minimum swaps for this level  pass the current level's values to the helper function calculates the minimum number of swaps required to sort vec add those swaps to the total answer.
            result += self.countMinSwapsToSort(vec)
        # return the sum of minimum swaps required to sort every level of the binary tree.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)