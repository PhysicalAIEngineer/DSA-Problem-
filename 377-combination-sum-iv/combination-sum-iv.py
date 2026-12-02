# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # store the total number of elements in nums.
        self.n = 0
        # memoization table: t[target][idx] stores the number of combinations possible when the remaining target is `target` and currently considering nums[idx] -1 means that this state has not been calculated yet.
        self.t = []
    def solve(self, nums: list[int], target: int, idx: int) -> int:
        # base case : if the remaining target becomes 0 have found one valid combination return 1 because this particular sequence of choices successfully forms the required target.
        if target == 0:
            return 1
        # if have considered every element there are no more elements available to choose if the remaining target becomes negative have exceeded the required target in either situation, this recursive path cannot produce a valid combination.
        if idx >= self.n or target < 0:
            return 0
        # memoization : check whether the answer for the current state (remaining target, current index) was calculated before if it was calculated, return the stored answer instead of repeating the recursive calculations.
        if self.t[target][idx] != -1:
            return self.t[target][idx]
        # take : choose the current element nums[idx] subtract its value from the remaining target pass index 0 again because elements can be reused any number of times starting again from index 0 allows us to choose any element, including the same element in the next position of the combination.
        take_idx = self.solve(nums, target - nums[idx], 0)
        # not take : do not choose the current element keep the remaining target unchanged move to idx + 1 so that we consider the next element instead of selecting the current element.
        reject_idx = self.solve(nums, target, idx + 1)
        # store and return : calculate the total number of combinations by adding both possibilities:
        # 1. take_idx: number of combinations when we choose nums[idx].
        # 2. reject_idx: number of combinations when we skip nums[idx].
        # store the result in the memoization table so that this state does not need to be calculated again.
        self.t[target][idx] = take_idx + reject_idx
        # return the calculated number of combinations.
        return self.t[target][idx]
    def combinationSum4(self, nums: list[int], target: int) -> int:
        # store the total number of elements in nums.
        self.n = len(nums)
        # create a 2D memoization table.
        # 1. number of rows: target + 1, representing remaining targets from 0 to target.
        # 2. number of columns: self.n, representing indices from 0 to self.n - 1. initially, every state contains -1, which indicates that it has not been calculated yet.
        self.t = [[-1] * self.n for _ in range(target + 1)]
        # start the recursive process with:
        # 1. target = original target
        # 2. idx = 0, meaning start considering elements from the first index.
        # return the total number of valid ordered combinations.
        return self.solve(nums, target, 0)

# Time Complexity : O(N)
# Space Complexity : O(N)