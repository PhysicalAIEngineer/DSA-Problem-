# Brute Force Code & Optimal Code
import heapq
class Solution:
    def longestSubarray(self, nums, limit):
        # store the total number of elements in nums.
        n = len(nums)
        # intialize two heaps 
        # max heap to simulate a max heap, store negative values each entry contains (-nums[index], index) the negative value allows the largest original number to appear at the top of the heap the index helps us identify elements that are no longer inside the current sliding window.
        maxPq = []
        # min heap store (value, index) the smallest value appears at the top the index helps us identify outdated elements.
        minPq = []
        # left pointer of the sliding window.
        i = 0
        # right pointer of the sliding window.
        j = 0
        # store the maximum length of any valid window.
        maxLength = 0
        # expand the window using the winodw using right pointer
        while j < n:
            # insert the current element into the max heap store its negative value so that the largest original number appears at maxPq[0] also store its index for lazy deletion.
            heapq.heappush(maxPq, (-nums[j], j))
            # insert the current element into the min heap the smallest original number appears at minPq[0] also store its index for lazy deletion.
            heapq.heappush(minPq, (nums[j], j))
            # check wheater the current window is valid a window is valid when: maximum element - minimum element <= limit
            # 1. -maxPq[0][0] gives the maximum original value.
            # 2. minPq[0][0] gives the minimum original value.
            # if their difference exceeds limit, the window is invalid and we must shrink it.
            while -maxPq[0][0] - minPq[0][0] > limit:
                # find the smaller index among the current maximum and minimum elements these two extreme elements are responsible for making the current window invalid move the left pointer just beyond the earlier of these two elements this guarantees that at least one of the offending extreme elements leaves the window.
                i = min(maxPq[0][1], minPq[0][1]) + 1
                # remove outdated element from max heap  the max heap may contain elements that are no longer inside the current window element is outdated when its index is smaller than the current left pointer remove outdated elements from the top only need to remove outdated elements from the top because elements deeper inside the heap cannot affect the current maximum.
                while maxPq and maxPq[0][1] < i:
                    heapq.heappop(maxPq)
                # remove outdated elements from min heap similarly, remove outdated elements from the top of the min heap after this cleanup:
                # 1. maxPq[0] represents the current maximum.
                # 2. minPq[0] represents the current minimum.
                while minPq and minPq[0][1] < i:
                    heapq.heappop(minPq)
            # update the maximum valid window length at this point, the current window [i, j] is valid its length is j - i + 1 update maxLength if this window is longer than every previously encountered valid window.
            maxLength = max(maxLength, j - i + 1)
            # move the right pointer forward to include the next element in the sliding window.
            j += 1
        # return the length of the longest valid subarray.
        return maxLength

# Time Complexity : O(N)
# Space Complexity : O(N)