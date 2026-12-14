# Brute Force Code & Optimal Code
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]):
        # store the total number of elements in nums.
        n = len(nums)
        # initialize the left pointer the starting index of the current sliding window.
        left = 0
        # initialize the right pointer the ending index of the current sliding window.
        right = 0
        # store the sum of all elements inside the current sliding window initially, the window is empty so its sum is zero.
        current_sum = 0
        # store the minimum length of a subarray whose sum is greater than or equal to target initialize it to n + 1 because the maximum possible subarray length is n therefore, n + 1 indicates that no valid subarray has been found yet.
        minimum_length = n + 1
        # expand the sliding window continue expanding the window while the right pointer remains inside the array.
        while right < n:
            # include the current element in the window the current window now contains elements from index left through right update the window sum by adding nums[right].
            current_sum += nums[right]
            # shrink the window while it is valid check whether the current window sum is greater than or equal to the target if this condition is true, the current window is a valid subarray try to make this valid window smaller by removing elements from its left side continue shrinking while the window remains valid.
            while current_sum >= target:
                # calculate the current window length since both left and right are inclusive: window length = right - left + 1 update minimum_length if the current valid window is shorter than the previously discovered valid windows.
                minimum_length = min(minimum_length, right - left + 1)
                # remove the leftmost element from the current sliding window after removing nums[left], the window sum represents the remaining elements.
                current_sum -= nums[left]
                # move the left pointer one position forward this shrinks the window from the left side and helps us search for a shorter valid subarray.
                left += 1
            # move the right pointer one position forward this expands the window to include the next element in the next iteration.
            right += 1
        # return the minimum subarray length  if minimum_length is still n + 1 no valid subarray was found therefore, return 0 otherwise, return the minimum length of the valid subarray discovered.
        return 0 if minimum_length == n + 1 else minimum_length

# Time Complexity : O(N)
# Space Complexity : O(N)