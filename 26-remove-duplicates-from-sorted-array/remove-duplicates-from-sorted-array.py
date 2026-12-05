# Brute Force Code & Optimal Code
class Solution:
    def removeDuplicates(self, nums: List[int]):
        # initialize the left pointer to 1 the left pointer represents the index where the next unique element should be placed.
        left = 1
        # traverse the array starting from the second element the right pointer examines every element to determine whether it is different from the previous element.
        for right in range(1, len(nums)):
            # since the array is sorted, duplicate elements appear next to each other. therefore, if the current element is different from the previous element, it must be a new unique element.
            if nums[right] != nums[right - 1]:
                # place the newly discovered unique element at the position indicated by the left pointer
                nums[left] = nums[right]
                # move the left pointer forward because have successfully placed one more unique element the next unique element, if found, will be placed at this new position.
                left += 1
        # left pointer represents the total number of unique elements the first 'left' positions of nums contain all unique elements in their original sorted order.
        return left

# Time Complexity : O(N)
# Space Complexity : O(N)