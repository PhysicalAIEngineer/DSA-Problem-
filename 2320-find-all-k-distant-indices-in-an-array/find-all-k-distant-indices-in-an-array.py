# Brute Force Code & Optimal Code
class Solution:
    def findKDistantIndices(self, nums: List[int], key: int, k: int) -> List[int]:
        # store the total number of elements in the array.
        n = len(nums)
        # list stores all indices i that satisfy the condition there exists an index j such that nums[j] == key and abs(i - j) <= k.
        result = []
        # traverse the array to find every occurrence of key.
        for j in range(n):
            # check whether the current element is equal to key.
            if nums[j] == key:
                # calculate the starting index of the valid range cannot go below index 0.
                start = max(j - k, 0)
                # calculate the ending index of the valid range cannot go beyond the last index (n - 1).
                end = min(j + k, n - 1)
                # check whether result already contains some indices.
                if len(result) > 0 and result[-1] >= start:
                    # new range overlaps with or touches an index already included in result result[-1] is the last index already added start from the next index to avoid duplicates.
                    start = result[-1] + 1
                # add every index from start to end.
                for i in range(start, end + 1):
                    # append the current valid index.
                    result.append(i)
        # return all valid indices in ascending order.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)