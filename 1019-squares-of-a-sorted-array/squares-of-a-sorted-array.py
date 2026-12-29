# Brute Force Code & Optimal Code
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        # get the total number of elements in the input array.
        n = len(nums)
        # create a result array of size n store the squared values in ascending order.
        result = [0] * n
        # initialize two pointers:
        # 1. i points to the first element (leftmost).
        # 2. j points to the last element (rightmost).
        i = 0
        j = n - 1
        # pointer k represents the position where the next largest squared value should be placed start from the last index because we are filling the result array from right to left.
        k = n - 1
        # continue until every position in the result array has been filled.
        while k >= 0:
            # calculate the square of the leftmost element.
            a = nums[i] * nums[i]
            # calculate the square of the rightmost element.
            b = nums[j] * nums[j]
            # compare the two squared values.
            if a > b:
                # leftmost element has the larger square place that square at the current result position.
                result[k] = a
                # move the left pointer one position forward because nums[i] has already been processed.
                i += 1
            else:
                # rightmost element has the larger or equal square place that square at the current result position.
                result[k] = b
                # move the right pointer one position backward because nums[j] has already been processed.
                j -= 1
            # move the result pointer one position backward the next largest square will be placed at the previous position.
            k -= 1
        # return the array containing all squared values in ascending order.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)