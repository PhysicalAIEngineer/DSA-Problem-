# Brute Force Code & Optimal Code
class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        # store the total number of elements in the array.
        n = len(nums)
        # traverse the array from left to right stop at n-2 because we access nums[i+1].
        for i in range(n - 1):
            # check whether the current element and the next element are equal and non-zero.
            if nums[i] == nums[i + 1] and nums[i] != 0:
                # double the current element
                nums[i] *= 2
                # replace the next element with zero.
                nums[i + 1] = 0
        # move all non zero elements to the left  j represents the position where the next non-zero element should be placed.
        j = 0
        # traverse every element in the modified array.
        for i in range(n):
            # if the current element is non-zero move it to position j.
            if nums[i] != 0:
                # place the non-zero element at index j.
                nums[j] = nums[i]
                # move j forward to the next available position.
                j += 1
        # fill all remaining positions with zero all non-zero elements are now placed before index j fill the remaining positions with zeros.
        while j < n:
            nums[j] = 0
            # move to the next position.
            j += 1
        # return the modified array.
        return nums

# Time Complexity : O(N)
# Space Complexity : O(N)