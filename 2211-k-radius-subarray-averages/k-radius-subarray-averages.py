# Brute Force Code & Optimal Code
class Solution:
    def getAverages(self, nums: List[int], k: int) -> List[int]:
        # store the total number of elements in the array.
        n = len(nums)
        # if k is zero, the window contains only the current element therefore, the average at every position is the element itself, so we can directly return the original array.
        if k == 0:
            return nums
        # initialize the result array with -1 at every position a position will remain -1 if there are not enough elements on both sides to form a complete window.
        result = [-1] * n
        # calculate the required sliding window size the window contains k elements on the left + 1 centre element + k elements on the right total window size = 2 * k + 1.
        window_size = 2 * k + 1
        # if the entire array is smaller than the required window size, no valid average can be calculated return the result array containing only -1.
        if n < window_size:
            return result
        # initialize the left boundary of the first window.
        left = 0
        # initialize the right boundary of the first window since the window contains 2 * k + 1 elements its first window covers indices 0 through 2 * k.
        right = 2 * k
        # middle index of the first window is k.
        centre = k
        # initialize the sum of the current sliding window.
        window_sum = 0
        # calculate the sum of all elements in the first window the range includes both left and right boundaries.
        for i in range(left, right + 1):
            # add the current element to the window sum.
            window_sum += nums[i]
        # calculate the average of the first complete window integer division (//) is used because the problem requires the floor of the average store the average at the centre index.
        result[centre] = window_sum // window_size
        # move the centre one position forward because the next sliding window will have the next centre.
        centre += 1
        # move the right boundary forward to include the next element entering the window.
        right += 1
        # continue sliding the window while the right boundary remains within the array.
        while right < n:
            # get the element at the left boundary element is leaving the current window when the window moves one position forward.
            out_of_window = nums[left]
            # get the new element at the right boundary element is entering the current window.
            came_to_window = nums[right]
            # update the window sum in constant time first, subtract the element leaving the window then add the element entering the window this avoids recalculating the sum of the entire window for every new centre.
            window_sum = window_sum - out_of_window + came_to_window
            # calculate the average of the updated window and store it at the current centre index.
            result[centre] = window_sum // window_size
            # move the centre forward to the next position.
            centre += 1
            # move the left boundary forward because its current element has left the window.
            left += 1
            # move the right boundary forward to include the next element in the following window.
            right += 1
        # return the result array containing all calculated averages and -1 for positions without a complete window.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)