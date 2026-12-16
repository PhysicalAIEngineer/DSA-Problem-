# Brute Force Code & Optimal Code
class Solution:
    def numSubarraysWithSum(self, nums, goal):
        # count the number of consecutive zeros that have been removed from the beginning of the current sliding window these zeros represent additional possible starting positions for valid subarrays ending at the current right pointer.
        prefix_zeros = 0
        # store the sum of all elements inside the current sliding window, from index i to index j.
        window_sum = 0
        # store the total number of subarrays whose sum is exactly equal to goal.
        count = 0
        # initialize the left pointer of the sliding window it represents the starting index of the current window.
        i = 0
        # initialize the right pointer of the sliding window it represents the current element being processed.
        j = 0
        # traverse the array using the right pointer.
        while j < len(nums):
            # include the current element in the sliding window update the sum by adding nums[j].
            window_sum += nums[j]
            # shrink the window while either of these conditions is satisfied:
            # 1. nums[i] == 0: removing a leading zero does not change the window sum, so it creates another possible starting position for a valid subarray.
            # 2. window_sum > goal: current window sum is too large, so must remove elements from the left until the sum becomes at most goal i < j ensures that we do not remove the rightmost element itself during this shrinking process.
            while i < j and (nums[i] == 0 or window_sum > goal):
                # check whether the element leaving the window is equal to 1 if remove a 1, the starting position of the current window moves past a useful element previously counted leading zeros no longer belong to the new window, so reset their count.
                if nums[i] == 1:
                    prefix_zeros = 0
                # otherwise, the element leaving the window is 0 removing this zero does not change window_sum however, it creates one additional possible starting position for a subarray with the same sum.
                else:
                    prefix_zeros += 1
                # remove the leftmost element from the current window by subtracting it from window_sum removing zero leaves the sum unchanged removing one decreases the sum by one.
                window_sum -= nums[i]
                # move the left pointer forward because nums[i] is no longer part of the window.
                i += 1
            # check whether the current window has the required sum.
            if window_sum == goal:
                # count the current window as one valid subarray also count every additional valid subarray that can be formed by excluding one or more of the leading zeros represented by prefix_zeros therefore: 1 = current window itself & prefix_zeros = additional starting positions.
                count += 1 + prefix_zeros
            # move the right pointer forward to include the next element in the sliding window.
            j += 1
        # return the total number of subarrays whose sum is exactly equal to goal.
        return count

# Time Complexity : O(N)
# Space Complexity : O(N)