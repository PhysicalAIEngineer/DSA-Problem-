# Brute Force Code
class Solution:
    def backtrack(self, nums: list[int], index: int, current: list[int], result: list[list[int]]):
        # check whether the current subsequence contains at least two elements subsequence with one element is not valid for this problem therefore add it to the result only when its length is > 1
        if len(current) > 1:
            # add copy of the current subsequence to the result without copying result could contains references to the same list and later modificcation would affect previously stored subsequence
            result.append(current.copy())
        # create set to store values already considered at the current recursion level 
        stores_values = set()
        # explore all possible elements starting from index start from index instend of 0 because subseqeunce must preserve the original relative order of array element so, self.n represents the total number of element in nums
        for i in range(index, self.n):
            # check two conditions before choosing nums[i]
            # condition 1 : either the current subsequnece is empty or nums[i] must be greater than or equal to the last element already present in curr that subsequence is non decreasing
            # condition 2: nums[i] must not have already been considered at the current recursion level this prevent generating duplicates subsequences
            if ((not current or nums[i] >= current[-1]) and nums[i] not in stores_values):
                # choose : add the current element to the subsquence since nums[i] satifies to non decreasing condition current remain valid non decreasing subsequence
                current.append(nums[i])
                # explore : recursively search for the next element pass i + 1 because subsequent element must come after the current element in the original array this prevent the order required for subsequence and ensures that an array index is not reused
                self.backtrack(nums, i + 1, current, result)
                # unchose : remove the last element that added this restores current to its previous state so that can explore another possible choice
                current.pop()
                # mark nums[i] as already considered at this recursion level if the same values appears again in the remaining array at this level it will be skipped add the value after exploring its branch because to explore this values once first
                stores_values.add(nums[i])
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:
        # stores the total number of element in input array this is used by backtrack() to determine when to the loop should stop
        self.n = len(nums)
        # create an empty list to store all valid subsequence 
        result = []
        # create an empty list to bulid one subsequence at times
        current = []
        # start the backtracking process from index 0 
        self.backtrack(nums, 0, current, result)
        # return all unique non decreasing subsequence 
        return result 

# Time Complexity : O(N)
# Space Complexity : O(N)