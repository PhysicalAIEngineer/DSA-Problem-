# Brute Force Code & Optimal Code
class Solution:
    def minMoves(self, nums: list[int], limit: int) -> int:
        # get the total number of elements in nums.
        n = len(nums)
        # create the diffrence array  every element in nums must be between 1 and limit therefore, the minimum possible pair sum is 1 + 1 = 2 maximum possible pair sum is: limit + limit = 2 * limit create a difference array to perform range updates efficiently instead of updating every target sum individually for every pair extra positions allow us to cancel range updates immediately after their ending boundaries.
        diffrence = [0] * (2 * limit + 2)
        # process every symmetric pair  only the first half of the array because every element in the first half forms a pair with its corresponding element in the second half symmetric partner of index i is n - 1 - i  each pair must have the same target sum.
        for i in range(n // 2):
            # get the first element of the current symmetric pair.
            a = nums[i]
            # get the second element of the current symmetric pair.
            b = nums[n - 1 - i]
            # find the range where one move is sufficient determine all possible target sums that can be achieved by changing at most one element of the current pair to calculate the smallest possible target sum using one change, keep the smaller element unchanged and replace the larger element with 1. therefore minVal = min(a, b) + 1 to calculate the largest possible target sum using one change, keep the larger element unchanged and replace the smaller element with limit therefore maxVal = max(a, b) + limit every target sum in [minVal, maxVal] requires at most one move for this pair.
            minVal = min(a, b) + 1
            maxVal = max(a, b) + limit
            # initially assume two moves for every sum  that this pair requires two moves for every possible target sum the valid target sums range from 2 to 2 * limit add 2 at index 2 to indicate that the cost increases by 2 starting from target sum 2.
            diffrence[2] += 2
            # add -2 immediately after the maximum possible sum this cancels the previous +2 update together, these two updates represent +2 over the inclusive range [2, 2 * limit] difference array range update: diffrence[L] += value & diffrence[R + 1] -= value
            diffrence[2 * limit + 1] -= 2
            # reduce the cost to one move for every target sum between minVal and maxVal change either a or b to achieve that sum initially assigned a cost of 2 moves however, only 1 move is actually necessary therefore, subtract 1 from the cost throughout the inclusive range [minVal, maxVal] start the reduction at minVal.
            diffrence[minVal] -= 1
            # cancel the reduction immediately after maxVal these two updates represent: -1 over the inclusive range [minVal, maxVal].
            diffrence[maxVal + 1] += 1
            # reduce the cost to zero moves if the target sum is already equal to a + b the current pair is already correct therefore, no modification is required previously counted one move for this target sum, so subtract one more to make its total cost equal to zero.
            diffrence[a + b] -= 1
            # cancel this single-position reduction immediately after the original pair sum these updates represent -1 only at the position a + b.
            diffrence[a + b + 1] += 1
        # calculate prefix sum and find minimum cost  initialize the minimum number of moves to infinity compare the total cost of every possible target sum and keep the smallest one.
        result = float('inf')
        # traverse all possible target pair sums.
        # 1. minimum possible target sum = 2.
        # 2. maximum possible target sum = 2 * limit.
        for target_sum in range(2, 2 * limit + 1):
            # convert the difference array into a prefix sum add the previous prefix sum to the current difference value after this operation, diff[target_sum] represents the total number of moves required across all symmetric pairs if the common target sum is target_sum.
            diffrence[target_sum] += diffrence[target_sum - 1]
            # compare the current target sum total cost with the minimum cost found so far keep the smaller value.
            result = min(result, diffrence[target_sum])
        # return the minimum number of moves required to make every symmetric pair have the same sum.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)