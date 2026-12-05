# Brute Force Code & Optimal Code
class Solution:
    def maxDistance(self, nums1: list[int], nums2: list[int]) -> int:
        # store the total number of elements in nums1.
        m = len(nums1)
        # store the total number of elements in nums2.
        n = len(nums2)
        # initialize two pointers.
        # 1. left represents the current starting index in nums1 use this pointer to select the first element of a possible valid pair.
        left = 0
        # 2. right represents the current ending index in nums2 use this pointer to select the second element of a possible valid pair.
        right = 0
        # store the maximum valid distance found so far initially, no valid pair with a positive distance has been found, so the maximum distance is 0.
        maximum_distance = 0
        # continue traversing while both pointers are within their respective arrays.
        while left < m and right < n:
            # check whether the current pair is invalid a valid pair must satisfy: nums1[left] <= nums2[right] if nums1[left] is greater than nums2[right] the current pair is invalid.
            if nums1[left] > nums2[right]:
                # move the left pointer forward to consider the next element in nums1 since nums1 is sorted in non-increasing order moving left forward gives us a value that is less than or equal to the previous value this smaller value may satisfy the condition nums1[left] <= nums2[right].
                left += 1
            # otherwise, the current pair satisfies: nums1[left] <= nums2[right] therefore, it is a valid pair as long as left <= right.
            else:
                # calculate the distance between the current ending index and starting index update maximum_distance if the current valid distance is greater than the previous maximum distance.
                maximum_distance = max(maximum_distance, right - left)
                # move the right pointer forward to try to increase the distance since nums2 is sorted in non-increasing order moving right forward gives us a value that is less than or equal to the previous value the next pair might still be valid so continue exploring.
                right += 1
        # return the largest valid distance found.
        return maximum_distance

# Time Complexity : O(N)
# Space Complexity : O(N)