# Brute Force Code & Optimal Code
class Solution:
    def minPairSum(self, nums: list[int]):
        # sort the array in ascending order after sorting:
        # - 1. smallest element will be at index 0.
        # - 2. largest element will be at the last index.
        nums.sort()
        # store the maximum pair sum among all the pairs formed
        maximum_result = 0
        # Initialize two pointers
        # 1. left points to the smallest remaining element.
        left = 0
        # 2. right points to the largest remaining element.
        right = len(nums) - 1
        # continue forming pairs while the two pointers have not crossed each other.
        while left < right:
            # pair the smallest remaining element with the largest remaining element calculate the sum of the current pair.
            current_sum = nums[left] + nums[right]
            # update the maximum pair sum if the current pair has a larger sum than all previous pairs
            maximum_result = max(maximum_result, current_sum)
            # move the left pointer forward to the next smallest remaining element.
            left += 1
            # move the right pointer backward to the next largest remaining element.
            right -= 1
        # return the maximum pair sum obtained after optimally pairing all elements.
        return maximum_result

# Time Complexity : O(Nlog)
# Space Complexity : O(N)