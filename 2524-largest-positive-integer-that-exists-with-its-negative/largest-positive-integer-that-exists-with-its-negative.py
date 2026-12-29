# Brute Force Code & Optimal Code
class Solution:
    def findMaxK(self, nums: List[int]) -> int:
        # sort the array in ascending order after sorting:
        # 1. negative numbers appear on the left.
        # 2. positive numbers appear on the right.
        nums.sort()
        # intalize two pointer 
        # 1. pointer i starts from the first index it points to the smallest element in the array.
        i = 0
        # 2. pointer j starts from the last index it points to the largest element in the array.
        j = len(nums) - 1
        # search fro positive and negative pairs  continue searching while the two pointers have not met or crossed each other.
        while i < j:
            # check whether the absolute value of the left element is equal to the right element since nums[i] is generally negative and nums[j] is positive, this checks whether both -k and k exist in the array.
            if -nums[i] == nums[j]:
                # matching positive-negative pair is found because are checking the largest positive values first, nums[j] is the largest valid positive integer.
                return nums[j]
            # absolute value of the left element is smaller than the right element.
            elif -nums[i] < nums[j]:
                # right-side positive number is too large move j one position left to check a smaller positive number.
                j -= 1
            # absolute value of the left element is greater than the right element.
            else:
                # negative element has a larger absolute value than the positive element move i one position right to check a negative number closer to zero.
                i += 1
        # if no matching positive-negative pair is found return -1.
        return -1

# Time Complexity : O(N)
# Space Complexity : O(N)