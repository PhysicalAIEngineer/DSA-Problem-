# Brute Force Code & Optimal Code
from collections import deque
class Solution:
    def shortestSubarray(self, nums: List[int], K: int) -> int:
        # store the total number of elements in nums.
        N = len(nums)
        # deque stores indices of prefix sums maintain the prefix sums corresponding to these indices in increasing order.
        deq = deque()
        # cumulativeSum[i] stores the sum of nums[0] through nums[i].
        cumulativeSum = [0] * N
        # store the minimum length of a valid subarray initially, no valid subarray has been found.
        result = float('inf')
        # start processing the array from index 0.
        j = 0
        # calculate prefix sum 
        while j < N:
            # if this is the first element, its prefix sum is simply the element itself.
            if j == 0:
                cumulativeSum[j] = nums[j]
            else:
                # add the current element to the previous prefix sum.
                cumulativeSum[j] = cumulativeSum[j - 1] + nums[j]
            # check subarray starting from index 0  if the prefix sum itself is >= K the subarray nums[0:j+1] is valid.
            if cumulativeSum[j] >= K:
                # its length is j + 1.
                result = min(result, j + 1)
            # remove indices from the front  check whether the difference between the current prefix sum and the oldest prefix sum in the deque is at least K this difference represents the sum of a subarray: nums[deq[0]+1 : j+1].
            while (deq and cumulativeSum[j] - cumulativeSum[deq[0]] >= K):
                # calculate the length of the valid subarray.
                length = j - deq[0]
                # update the shortest valid subarray length.
                result = min(result, length)
                # Remove the front index because it has already
                # produced a valid subarray.
                deq.popleft()
            # maintain increasing prefix sums  if the current prefix sum is smaller than or equal to the prefix sum at the back of the deque, remove that older index.
            while (deq and cumulativeSum[j] <= cumulativeSum[deq[-1]]):
                # remove the less useful index from the back.
                deq.pop()
            # add the current index to the back of the deque.
            deq.append(j)
            # move to the next array index.
            j += 1
        # if result is still infinity, no valid subarray exists otherwise, return the shortest valid subarray length.
        return -1 if result == float('inf') else result

# Time Complexity : O(N)
# Space Complexity : O(N)