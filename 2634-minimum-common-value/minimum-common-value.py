# Brute Force Code & Optimal Code
class Solution:
    def getCommon(self, nums1: List[int], nums2: List[int]) -> int:
        # get the total number of elements in the first array.
        m = len(nums1)
        # get the total number of elements in the second array.
        n = len(nums2)
        # initialize two pointers:
        # 1. i points to the current element in nums1.
        # 2. j points to the current element in nums2.
        # initially, both pointers start from index 0.
        i = 0
        j = 0
        # continue while both pointers are within their respective array boundaries.
        while i < m and j < n:
            # both current elements are equal.
            if nums1[i] == nums2[j]:
                # found a common element since both arrays are sorted in ascending order and are traversing from left to right this is the smallest common element.
                return nums1[i]
            # current element in nums1 is smaller.
            elif nums1[i] < nums2[j]:
                # move the pointer in nums1 forward nums1[i] is smaller than nums2[j] so it cannot match nums2[j] or any earlier element already processed in nums2 need a larger value from nums1.
                i += 1
            # current element in nums2 is smaller.
            else:
                # move the pointer in nums2 forward nums2[j] is smaller than nums1[i] so need a larger value from nums2 to find a possible match.
                j += 1
        # if the loop finishes, at least one array has been completely traversed without finding a match therefore, no common element exists.
        return -1

# Time Complexity : O(N)
# Space Complexity : O(N)