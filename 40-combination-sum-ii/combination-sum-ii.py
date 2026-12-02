# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # store all valid combinations whose sum equals target.
        self.result = []
    def solve(self, candidates: list[int], target: int, curr: list[int], idx: int) -> None:
        # base case : if the remaining target becomes negative the sum of the selected elements has exceeded the original target since candidates contain positive numbers adding more elements cannot make the sum smaller therefore, this recursive path cannot produce a valid combination, so we stop exploring it.
        if target < 0:
            return
        # if the remaining target becomes 0 the sum of the selected elements equals the original target therefore, we have found one valid combination.
        if target == 0:
            # store a copy of the current combination use copy() because curr is a mutable list that will be modified by append() and pop() during the backtracking process without copy(), the result would store a reference to curr, and later modifications could change it.
            self.result.append(curr.copy())
            # return because the current combination is already complete.
            return
        # try all possible candidates  start the loop from idx instead of index 0 this ensures that we only consider candidates from the current index onward because the array is sorted, this also helps us generate combinations in a consistent order.
        for i in range(idx, len(candidates)):
            # skip duplicates check whether the current candidate is equal to the previous candidate i > idx ensures that we skip duplicates only within the same recursion level if candidates[i] == candidates[i - 1] already explored this value at the current recursion level therefore, choosing it again here would generate duplicate combinations.
            if i > idx and candidates[i] == candidates[i - 1]:
                continue
            # choose : include the current candidate in the combination append() adds candidates[i] to the end of curr.
            curr.append(candidates[i])
            # recursive call : recursively search for the remaining target subtract the selected candidate from target because this candidate is now part of curr pass i + 1 as the next starting index this is important because each candidate can be used only once starting from i + 1 prevents the current candidate from being selected again.
            self.solve(candidates, target - candidates[i], curr, i + 1)
            # undo / backtack : remove the last selected candidate from curr restores curr to its previous state now the loop can try another candidate without keeping the previous selection.
            curr.pop()
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        # reset the result list so that it does not contain combinations from any previous method call.
        self.result = []
        # sort candidates in ascending order.
        candidates.sort()
        # create an empty list to store the current combination.
        curr = []
        # start the backtracking process.
        # 1. target = original target
        # 2. curr = empty combination
        # 3. idx = 0, meaning we can start from the first candidate.
        self.solve(candidates, target, curr, 0)
        # return all unique combinations whose sum equals target.
        return self.result

# Time Complexity : O(N)
# Space Complexity : O(N)