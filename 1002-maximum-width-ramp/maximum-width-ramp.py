# Brute Force Code & Optimal Code
class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        # store the total number of elements in the array.
        n = len(nums)
        # bulid the suffix maximum array  maximum_right[i] stores the maximum element present in the subarray nums[i ... n-1]
        maximum_right = [0] * n
        # suffix maximum of the last position is simply the last element itself because there are no elements to its right.
        maximum_right[n - 1] = nums[n - 1]
        # traverse the array from right to left already know the suffix maximum for index i+1 so can calculate the suffix maximum for index i.
        for i in range(n - 2, -1, -1):
            # maximum value from index i to the end is:
            # 1. current element nums[i].
            # 2. maximum value from index i+1 to the end.
            maximum_right[i] = max(maximum_right[i + 1], nums[i])
        # find the maximum ramp width : store the maximum ramp width found so far initially, no valid ramp has been found so the maximum width is 0.
        maximum_ramp = 0
        # initialize two pointers.
        # 1. left represents a possible starting index of the ramp.
        # 2. right represents the ending index of the ramp.
        left = 0
        right = 0
        # move the right pointer from the beginning to the end of the array.
        while right < n:
            # check whether the current left index can form a valid ramp with any index from right onward maximum_right[right] is the maximum element in the range nums[right ... n-1] if nums[left] is greater than this maximum then nums[left] is greater than every element from index right to the end of the array therefore, the current left index cannot form a valid ramp with right or any later index move left forward to try another starting index.
            while left < right and nums[left] > maximum_right[right]:
                # discard the current starting index because it cannot produce a valid ramp ending at the current right index or any later index.
                left += 1
            # at this point, nums[left] <= maximum_right[right] this means there is at least one index j >= right where nums[left] <= nums[j] since right is the current ending index update the maximum width using right - left.
            maximum_ramp = max(maximum_ramp, right - left)
            # move the right pointer forward to consider the next possible ending index.
            right += 1
        # return the largest ramp width found.
        return maximum_ramp

# Time Complexity : O(N)
# Space Complexity : O(N)