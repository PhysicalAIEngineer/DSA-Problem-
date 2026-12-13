# Brute Force Code & Optimal Code
class Solution:
    def maxFrequency(self, nums: list[int], k: int, numoperations: int) -> int:
        # find the maximum possible values element in nums and add k an element can be increased by at most k therefore, maximumValues represents the largest possible target value
        maximumvalues = max(nums) + k
        # create a difference map diffrence[value] stores the change in the number of elements that can be converted into a particular target value so, use a dictionary instead of an array 
        difference_map = {}
        # create a frequency dictionary frequency[value] stores the number of times that value appears in the original nums array.
        frequency_dictionary = {}
        # bulid frequency map an diffrence map traverse every element in nums.
        for num in nums:
            # count the freuqency of the current number increase the frequency of the current number if the number does not exist in the dictionary its initial frequency is treated as zero.
            frequency_dictionary[num] = frequency_dictionary.get(num, 0) + 1
            # find the convertible target range  the current number can be converted into any target value within distance k therefore, its valid target range is [num - k, num + k] clamp the left boundary to zero.
            left = max(num - k, 0)
            #find the convertible target range  the current number can be converted into any target value within distance k therefore, its valid target range is [num - k, num + k] clamp the right boundary to maxval. 
            right = min(num + k, maximumvalues)
            # update the diffrence map mark the beginning of the valid target range this means that starting from target left one additional original element can be converted into that target.
            difference_map[left] = difference_map.get(left, 0) + 1
            # mark the position immediately after the ending boundary this cancels the contribution of the current number after target right therefore, this number contributes only to target values in the range [left, right].
            difference_map[right + 1] = difference_map.get(right + 1, 0) - 1
            # mark the original number  ensure that the original number itself exists as a key in the difference map even if no range update starts or ends at this value still need to process it as a possible target adding zero does not change the difference count it only creates the key if necessary.
            difference_map[num] = difference_map.get(num, 0) + 0
        # process the diffrence map in sorted order at least one element can always remain unchanged so initialize the answer to 1.
        result = 1
        # stores the accumulated number of elements that can be converted into the current target.
        cumsum = 0
        # sort the difference-map keys and process them from the smallest value to the largest value sorting is necessary because we must calculate the cumulative effect of range updates in increasing target-value order.
        for target in sorted(difference_map):
            # add the current difference value to the accumulated count after this operation, cumSum represents the total number of original elements that can be converted into this target.
            cumsum += difference_map[target]
            # count element already equal to target get the number of elements that are already equal to the current target if target does not exist in nums its original frequency is zero.
            targetfrequency = frequency_dictionary.get(target, 0)
            # count element needing conversion cumsum includes all elements that can be converted into the current target this count also includes elements that are already equal to target subtract targetFreq to get the number of elements that still need conversion.
            needconversion = cumsum - targetfrequency
            # calculate maximum possible frequency can convert at most numOperations elements therefore, the number of additional elements that can become equal to target is the minimum of: elements needing conversion & available operations.
            maximumpossiblefrequency = min(needconversion, numoperations)
            # add the elements already equal to target this gives the maximum frequency achievable when the current target is selected.
            maximumpossiblefrequency += targetfrequency
            # update the overall maximumfrequency
            result = max(result, maximumpossiblefrequency)
        # return the maximum frequency found
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)