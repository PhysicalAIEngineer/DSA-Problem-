# Brute Force Code & Optimal Code
class Solution:
    def rearrangeArray(self, nums):
        # total number of elements in the input array.
        n = len(nums)
        # pointer for placing positive numbers.
        pi = 0
        # pointer for placing negative numbers.
        ni = 1
        # create a result array of size n initially, all positions contain 0 fill these positions with positive and negative numbers.
        result = [0] * n
        # traverse every number in the input array.
        for num in nums:
            # check whether the current number is positive.
            if num > 0:
                # place the positive number at the current positive index.
                result[pi] = num
                # move the positive pointer forward by 2 to reach the next even index.
                pi += 2
            else:
                # current number is negative place it at the current negative index.
                result[ni] = num
                # move the negative pointer forward by 2 to reach the next odd index.
                ni += 2
        # return the rearranged array.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)