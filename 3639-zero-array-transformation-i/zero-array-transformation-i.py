# Brute Force Code & Optimal Code
class Solution:
    def isZeroArray(self, nums: List[int], queries: List[List[int]]) -> bool:
        # total number of element in nums
        n = len(nums)
        # bulid the diffrence array using queries create diffrence array of size n so diffrence[i] represents the change in the number of available decrement operations starting at index i intially every position has zero decrement capacity
        diffrence_array = [0] * n
        # process every query in the queries list each query contains:
        # 1. query[0] -> startin index of the range
        # 2. query[1] -> ending index of the range
        # every query provides one decrement operation to each element inside its inclusive range [start, end]
        for query in queries:
            # extract the starting index of the current query
            start = query[0]
            # extract the ending index of the current query
            end = query[1]
            # each query provides exactly one decrement operation to every index in its range
            query_operation = 1
            # mark the beginning the range updates starting from index start the available decrement capacity increses by one
            diffrence_array[start] += query_operation
            # check wheather an index exists immediately after the ending index
            if end + 1 < n:
                # cancel the effect of this query starting from index end + 1 so substract query_operation because the query contribution must stop imeedinately after index end thefore this query affects only indices in the range [start, end]
                diffrence_array[end + 1] -= query_operation
        # calculate the the prefix sum create an array to store the total number of available decrement operation at every index after prefix sum result[i] represents the total number of queries that include index i
        result = [0] * n
        # store the accumulated sum of the diffrence array
        currentsum = 0
        # traverse the diffrence array from left to right
        for i in range(n):
            # add the current diffrence array value to the accumulated decrement capacity this recontructs the total number of decrement operation available at index i 
            currentsum += diffrence_array[i]
            # store the total available decrement operations for the current index
            result[i] = currentsum
        # check whether every element can become zero traverse every element of the original nums array
        for i in range(n):
            # to reduce num[i] to zero need to least nums[i] decrement operation thefore needed result[i] >= nums[i] if the available decrement operation are insufficient this element cannot becomes zero
            if result[i] < nums[i]:
                # at least one element cannot becomes zero therefore the entire array cannot be transformed into zero array
                return False
        # every element has enough available decrement operation to becomes zero
        return True

# Time Complexity : O(N)
# Space Complexity : O(N) 
        