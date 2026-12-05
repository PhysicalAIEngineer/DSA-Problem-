# Brute Force Code & Optimal Code
class Solution:
    def longestBalanced(self, nums: list[int]) -> int:
        # store the total number of elements in the input array.
        n = len(nums)
        # store the maximum length of a balanced subarray found so far initially, no balanced subarray has been processed so the maximum length is 0.
        maximum_length = 0
        # choose the starting index try every possible starting index of a subarray each iteration fixes the left boundary of the current subarray.
        for left in range(n):
            # create a set to store all distinct even numbers present in the current subarray set automatically stores only unique elements if an even number appears multiple times it is stored only once.
            even = set()
            # create another set to store all distinct odd numbers present in the current subarray duplicate odd numbers are also stored only once.
            odd = set()
            # extend the subarray starting from the current left index extend the subarray one element at a time the right pointer represents the ending index of the current subarray.
            for right in range(left, n):
                # check whether the current element is even an integer is even if its remainder when divided by 2 is 0.
                if nums[right] % 2 == 0:
                    # add the current even number to the even set if this number is already present the set remains unchanged because sets automatically ignore duplicates.
                    even.add(nums[right])
                # otherwise, the current element is odd.
                else:
                    # add the current odd number to the odd set duplicate odd numbers are automatically ignored by the set.
                    odd.add(nums[right])
                # check whethear the subarray is balanced  a subarray is balanced when the number of distinct even elements equals the number of distinct odd elements.
                # 1. len(even) gives the number of distinct even values.
                # 2. len(odd) gives the number of distinct odd values.
                if len(even) == len(odd):
                    # calculate the length of the current subarray both left and right indices are included so the length is: right - left + 1 update maximum_length if the current balanced subarray is longer.
                    maximum_length = max(maximum_length, right - left + 1)
        # return the maximum length of a balanced subarray found after examining all possible subarrays.
        return maximum_length

# Time Complexity : O(N)
# Space Complexity : O(N)