# Brute Force Code & Optimal Code
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # sort the first array in ascending order.
        nums1.sort()
        # sort the second array in ascending order.
        nums2.sort()
        # get the total number of elements in the first array.
        m = len(nums1)
        # get the total number of elements in the second array.
        n = len(nums2)
        # stores the distinct common elements found in both arrays.
        result = []
        # initialize two pointers:
        # 1. i points to the current element in nums1.
        # 2. j points to the current element in nums2.
        i = 0
        j = 0
        # find common element using two pointer  continue while both pointers are within their respective array boundaries.
        while i < m and j < n:
            # both current elements are equal.
            if nums1[i] == nums2[j]:
                # found a common element add it to the result array because skip duplicates below, each common element is added only once.
                result.append(nums1[i])
                # skip duplicates in the first array  move pointer i forward while the next element is equal to the current element this prevents adding the same value again from nums1.
                while i < m - 1 and nums1[i] == nums1[i + 1]:
                    i += 1
                # skip duplicates in the second array  move pointer j forward while the next element is equal to the current element this prevents processing the same common value repeatedly from nums2.
                while j < n - 1 and nums2[j] == nums2[j + 1]:
                    j += 1
                # move both pointers forward once more to process the next distinct values.
                i += 1
                j += 1
            # element in nums1 is smaller.
            elif nums1[i] < nums2[j]:
                # since nums1 is sorted, the current value cannot match nums2[j] or any earlier value already processed in nums2 move to the next element in nums1.
                i += 1
            # case 3: element in nums2 is smaller.
            else:
                # move to the next element in nums2 to search for a possible match.
                j += 1
        # return the array containing distinct common elements.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)