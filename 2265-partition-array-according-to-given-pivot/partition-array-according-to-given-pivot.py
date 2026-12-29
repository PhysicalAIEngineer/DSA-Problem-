# Brute Force Code & Optimal Code
class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        # total number of elements in the input array.
        n = len(nums)
        # count how many elements are smaller than the pivot.
        countless = 0
        # count how many elements are equal to the pivot.
        countequal = 0
        # traverse the input array to count elements smaller than and equal to the pivot.
        for num in nums:
            # if the current element is smaller than the pivot increase the smaller-element count.
            if num < pivot:
                countless += 1
            # if the current element is equal to the pivot increase the equal-element count.
            elif num == pivot:
                countequal += 1
        # pointer i: tracks the next available position for elements smaller than the pivot these elements occupy indices: 0 to countless - 1.
        i = 0
        # pointer j: tracks the next available position for elements equal to the pivot these elements occupy indices: countless to countless + countequal - 1.
        j = countless
        # pointer k: tracks the next available position for elements greater than the pivot these elements occupy the remaining positions.
        k = countless + countequal
        # create a result array of size n initially, all positions contain None.
        result = [None] * n
        # traverse the original array again this preserves the relative order of elements within each of the three categories.
        for num in nums:
            # case 1: current element is smaller than the pivot.
            if num < pivot:
                # place the element at the next available position in the smaller-elements section.
                result[i] = num
                # move the smaller-elements pointer forward.
                i += 1
            # case 2: current element is equal to the pivot.
            elif num == pivot:
                # place the element at the next available position in the equal-elements section.
                result[j] = num
                # move the equal-elements pointer forward.
                j += 1
            # case 3: current element is greater than the pivot.
            else:
                # place the element at the next available position in the greater-elements section.
                result[k] = num
                # move the greater-elements pointer forward.
                k += 1
        # return the rearranged array.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)