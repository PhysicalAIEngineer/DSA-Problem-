# Brute Force Code & Optimal Code
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        # store the total number of elements in nums.
        n = len(nums)
        # stores the length of the previous non-decreasing subarray.
        prevSubarrayLen = 0
        # starting index of the current subarray.
        i = 0
        # least one element can always form a valid subarray.
        result = 1
        # traverse the array and identify consecutive non-decreasing subarrays.
        while i < n:
            # start searching for the current non-decreasing subarray.
            j = i
            # extend the current subarray as long as the next element is greater than or equal to the current element.
            while j + 1 < n and nums[j] <= nums[j + 1]:
                # move j to the next element.
                j += 1
            # calculate the length of the current non-decreasing subarray
            length = j - i + 1
            # case 1: increase the current subarray length by 1 are allowed to modify at most one element therefore can potentially extend this subarray by one element however, the answer cannot exceed the array length n.
            result = max(result, min(length + 1, n))
            # case 2: merge the previous and current subarrays need at least two positions before the current subarray to perform the required merging check.
            if i >= 2:
                # check whether changing nums[i-1] can connect the previous subarray to the current subarray if nums[i-2] <= nums[i], the element at i-1 can potentially be modified to connect them.
                changeLeft = nums[i - 2] <= nums[i]
                # check whether changing nums[i] can connect the previous subarray to the current subarray make sure i+1 is a valid index before accessing it.
                changeCurr = (i + 1 < n) and (nums[i - 1] <= nums[i + 1])
                # if either modification allows the two subarrays to be connected, combine their lengths.
                if changeLeft or changeCurr:
                    # merged length is the length of the previous non-decreasing subarray plus the current length.
                    result = max(result, prevSubarrayLen + length)
            # save the current subarray length it will become the previous subarray length when process the next subarray.
            prevSubarrayLen = length
            # move i to the position immediately after the current non-decreasing subarray.
            i = j + 1
        # return the maximum non-decreasing subarray length found.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)