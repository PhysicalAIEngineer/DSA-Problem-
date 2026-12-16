# Brute Force Code & Optimal Code
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        # initalize the sliding window variables count the number of zeros currently present inside the sliding window.
        zeroCount = 0
        # store the maximum length of a valid window encountered so far the window length is calculated as j - i instead of j - i + 1 because we must delete exactly one element from the window.
        longestWindow = 0
        # initialize the left pointer of the sliding window it represents the starting index of the current window.
        i = 0
        # expand the sliding window traverse the array using the right pointer j right pointer expands the window by including one new element at each iteration.
        for j in range(len(nums)):
            # if the newly included element is 0 increase the zero counter by 1.
            # 1. if nums[j] is 0: (nums[j] == 0) evaluates to True, which is 1.
            # 2. if nums[j] is 1: (nums[j] == 0) evaluates to False, which is 0.
            zeroCount += (nums[j] == 0)
            # shirnk the window if its has too many zeros  are allowed to have at most one zero inside the current window if zeroCount becomes greater than 1 the current window is invalid keep moving the left pointer forward until the window contains at most one zero.
            while zeroCount > 1:
                # if the element being removed from the window is 0, decrease the zero counter if nums[i] is 1, zeroCount remains unchanged.
                zeroCount -= (nums[i] == 0)
                # move the left pointer one position forward this removes nums[i] from the current window.
                i += 1
            # update the maximum window length the current valid window contains elements from index i through index j its actual length is j - i + 1 however, the problem requires deleting exactly one element from the array therefore, subtract 1 from the window length (j - i + 1) - 1 = j - i update the maximum answer if this window produces a longer subarray after deletion.
            longestWindow = max(longestWindow, j - i)
        # return the maximum number of consecutive 1s that can remain after deleting exactly one element.
        return longestWindow

# Time Complexity : O(N)
# Space Complexity : O(N)