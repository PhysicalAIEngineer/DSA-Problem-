# Brute Force Code & Optimal Code
class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # sort both arrays in ascending order sorting allows us to compare elements using two pointers.
        nums1.sort()
        nums2.sort()
        # pointer i starts at the first element of nums1.
        i = 0
        # pointer j starts at the first element of nums2.
        j = 0
        # store the common elements, including duplicates.
        result = []
        # continue until either pointer reaches the end of its array.
        while i < len(nums1) and j < len(nums2):
            # if both elements are equal, we found a common element.
            if nums1[i] == nums2[j]:
                # add the common element to the result.
                result.append(nums1[i])
                # move both pointers forward because these two occurrences have been matched.
                i += 1
                j += 1
            # if nums1[i] is smaller, it cannot match nums2[j] or any later element in nums2.
            elif nums1[i] < nums2[j]:
                # move pointer i to check the next element in nums1.
                i += 1
            # otherwise, nums2[j] is smaller than nums1[i].
            else:
                # move pointer j to check the next element in nums2.
                j += 1
        # return all common elements duplicate elements are included according to their minimum frequency in the two arrays.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)