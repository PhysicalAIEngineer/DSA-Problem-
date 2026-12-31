# Brute Force Code & Optimal Code
class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        # store the total number of elements in nums.
        n = len(nums)
        # initialize the result array with -1 there are n-k+1 possible windows of size k if a window contains consecutive increasing elements will replace -1 with its last element.
        result = [-1] * (n - k + 1)
        # count represents the length of the current consecutive increasing sequence initially, the first element itself forms a sequence of length 1.
        count = 1
        # process the first window Check consecutive relationships between adjacent elements inside the first window first window contains indices 0 to k-1.
        for i in range(1, k):
            # check whether the current element is exactly one greater than the previous element.
            if nums[i] == nums[i - 1] + 1:
                # consecutive increasing sequence continues increase its length by 1.
                count += 1
            else:
                # consecutive sequence is broken start a new sequence from the current element.
                count = 1
        # if the consecutive sequence length equals k the entire first window is valid.
        if count == k:
            # store the last element of the first window.
            result[0] = nums[k - 1]
        # process the remaining window  i represents the index of the current window in the result array.
        i = 1
        # j represents the rightmost index of the current window the first window ends at index k-1 so the next window ends at index k.
        j = k
        # continue processing while j is inside nums.
        while j < n:
            # check whether the current element continues the consecutive increasing sequence.
            if nums[j] == nums[j - 1] + 1:
                # extend the current consecutive sequence.
                count += 1
            else:
                # consecutive order is broken start a new sequence from nums[j].
                count = 1
            # if count is at least k, the current window contains k consecutive increasing elements.
            if count >= k:
                # store the last element of this window.
                result[i] = nums[j]
            # move to the next result position.
            i += 1
            # move the right boundary to the next element.
            j += 1
        # return the result for all windows.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)