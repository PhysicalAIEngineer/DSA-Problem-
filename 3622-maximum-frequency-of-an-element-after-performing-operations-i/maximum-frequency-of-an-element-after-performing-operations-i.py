# Brute Force Code & Optimal Code
class Solution:
    def maxFrequency(self, nums: List[int], k: int, numOperations: int) -> int:
        # find the maximum possible target values so find the maximum element in nums and add k element can be incresed by at most k threfore no element can becomes greater than max(nums) + k use this values at the upper boundary of our frequency array
        maximum_possible_target = max(nums) + k
        # create frequency array of size maximum_possible_target + 1 initially frequency[i] represents the number of occurences of values i in the original nums array every index represents possible interger values
        frequency_array = [0] * (maximum_possible_target + 1)
        # count the frequency of each number traverse every element in nums
        for num in nums:
            frequency_array[num] += 1
        # bulid the prefix sum frequency array convert the frequency array into prefix sum array after this operation frequency[i] represents the total number of element in nums whose values are less then or equal to i this allows us to count the element inside any values range[leftnum, rightnum] 
        for i in range(1, maximum_possible_target + 1):
            frequency_array[i] += frequency_array[i - 1]
        # check every possible target values store the maximum achievable frequency found amoung all possible target values
        possible_target_values = 0
        # try every possible interger values as the target
        for target in range(maximum_possible_target + 1):
            # find the convertible values range original element can becomes target if absolute diffrence from target is at most k therefore target - k <= nums[i] <= target + k clamp the left boundary to zero because the frequency array starts at index zero
            leftnum = max(0, target - k)
            # clamp the right boundary to maximum_possible_target because maximum_possible_target is the largest represented values
            rightnum = min(maximum_possible_target, target + k)
            # count all element in the range count the number of original element whose values lies between leftnum and rightnum including both boundaries prefix sum formula : count(lefnum.......rightnum) = prefix[rightnum] - prefix[leftnum - 1] if leftnum == 0 there is no prefix values before index zero so subtract nothing
            totalcount = (frequency_array[rightnum] - (frequency_array[leftnum - 1] if leftnum > 0 else 0))
            # count the element already equal to target count how many element are already equal to the current target in the original array prefix sum formula : extract frequency of target = prefix[target] - prefix[target - 1] if target == 0 subtract nothing
            targetcount = (frequency_array[target] - (frequency_array[target - 1] if target > 0 else 0))
            # calculate the required conversions totalcount includes element already equal to target & element that can be converted into target subtract targetcount to obtain the number of elements that are not target
            needconversion = totalcount - targetcount
            # perfrom operation on at most numoperation element therefore can convert at most min(needconversion, numoperation) add these converted element to the element that were aleady equal to target
            maximumpossiblefrequency = (targetcount + min(needconversion, numOperations))
            # update the maximum achievable frequency found across all possible target values
            possible_target_values = max(possible_target_values,maximumpossiblefrequency)
        # return the maximum frequency achievable after performing at most numoperation operation
        return possible_target_values

# Time Complexity : O(N)
# Space Complexity : O(N)