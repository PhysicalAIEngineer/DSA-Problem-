# Brute Force Code & Optimal Code
class Solution:
    def maxFrequency(self, nums, k):
        # sort the array in ascending order its allows us to use sliding window where the rightmost element is always the largerst element then calulate the how many operation are needed to increase all smaller element in the window until they becomes equal to this largest element
        nums.sort()
        # store the total number of element in nums
        n = len(nums)
        # store the maximum frequency represents the maximum number of element that can be made equal using most k operations
        result = 0
        # intialize the left pointer of the sliding windows currnet window will be nums[i : j + 1]
        i = 0
        # store the sum of all element inside the currrent window maintaining this runnning sum allow to calculate the number of operations needed without repeatedly calculating the sum of the entire window
        currentsum = 0
        # sliding window expand the window by moving the right pointer j from the beginning the to end of the sorted array
        for j in range(n):
            # current target is nums[j] because the array is sorted in ascending orders nums[j] is the largest element in the current window to make every element in the current window to make every element in this window equal to this target by incrementing smaller element
            target = nums[j]
            # add the newly included element nums[j] to the runnning sum of the current window
            currentsum += nums[j]
            # check whethear the window is valid : calculate the number of operation requried to make element in the current window equal to target
            # 1. window target : (j - i + 1)
            # 2. target sum : (j - i + 1)  * target
            # 3. currentsum = currentsum
            # 4. required operations : target sum - current sum
            # if the required operation exceed k the current window is invalid
            if (j - i + 1) * target - currentsum > k:
                # remove the lettmost element from the window since nums[i] is no longer part of the window subtract its values from the running sum
                currentsum -= nums[i]
                # move the left pointer one position forward this reduces the window size and the number of operations needed to make all remaining element equal to the current target
                i += 1
            # update the maximum frequency calculate the current window size since the window contains only element that can be made equal using at most k operations it size represents a valid frequency update result if the current window is larger than the maximum frequency fodun so far
            result = max(result, j - i + 1)
        # return the maximum number of elements that can be made equal using at most k operations
        return result  

# Time Complexity : O(N)
# Space Complexity : O(N)