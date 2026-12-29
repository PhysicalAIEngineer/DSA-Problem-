# Brute Force Code & Optimal Code
class Solution:
    # binary search function: searches for the target element in the sorted array returns the index if found; otherwise, returns -1.
    def bSearch(self, arr, target):
        # initialize the left pointer to the first index.
        l = 0
        # initialize the right pointer to the last index.
        r = len(arr) - 1
        # continue searching while the search range is valid.
        while l <= r:
            # calculate the middle index this avoids potential integer 
            mid = l + (r - l) // 2
            # if the middle element equals the target have found the target.
            if arr[mid] == target:
                return mid
            # if the middle element is greater than the target search in the left half.
            elif arr[mid] > target:
                r = mid - 1
            # otherwise, the middle element is smaller than the target so search in the right half.
            else:
                l = mid + 1
        # target was not found in the array.
        return -1
    def checkIfExist(self, arr):
        # store the number of elements in the array.
        n = len(arr)
        # sort the array because binary search requires the elements to be in sorted order.
        arr.sort()
        # check every element as a possible first number.
        for i in range(n):
            # calculate twice the current element to find another element equal to 2 * arr[i].
            target = 2 * arr[i]
            # search for the target in the sorted array.
            j = self.bSearch(arr, target)
            # if the target exists and its index is different from the current element's index found two distinct array elements satisfying the condition.
            if j != -1 and j != i:
                return True
        # no valid pair was found.
        return False

# Time Complexity : O(N)
# Space Complexity : O(N)