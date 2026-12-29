# Brute Force Code & Optimal Code
class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        # total number of elements in the array.
        n = len(nums)
        # triangle requires exactly 3 sides if the array contains fewer than 3 elements, it is impossible to form a triangle.
        if n < 3:
            return 0
        # sort the array in ascending order after sorting: nums[i] <= nums[j] <= nums[k] this allows us to consider nums[k] as the largest side.
        nums.sort()
        # stores the total number of valid triplets that can form a triangle.
        count = 0
        # iterate from the last index towards index 2 nums[k] is treated as the largest side of the triangle start from n - 1 because it is the largest index stop at index 2 because we need at least two elements before k to form a triplet.
        for k in range(n - 1, 1, -1):
            # initialize two pointers for the remaining elements.
            # 1. i points to the first element.
            # 2. j points to the element immediately before k.
            i = 0
            j = k - 1
            # continue while the two pointers have not crossed.
            while i < j:
                # check the triangle inequality: nums[i] + nums[j] > nums[k] since the array is sorted: nums[i] <= nums[j] <= nums[k] the other two triangle inequalities are automatically satisfied for positive sides.
                if nums[i] + nums[j] > nums[k]:
                    # current pair (nums[i], nums[j]) can form a valid triangle with nums[k] more importantly, because the array is sorted every element between i and j - 1 is also greater than or equal to nums[i] therefore, all these pairs are valid: (nums[i], nums[j]) (nums[i + 1], nums[j])
                    count += (j - i)
                    # move the right pointer one position left already counted every valid pair that uses the current nums[j] as the second side, so we can move j backward.
                    j -= 1
                else:
                    # if nums[i] + nums[j] <= nums[k] the current pair cannot form a valid triangle since nums[i] is the smaller side need a larger value to increase the sum move the left pointer one position right.
                    i += 1
        # return the total number of valid triangle triplets.
        return count

# Time Complexity : O(N)
# Space Complexity : O(N)