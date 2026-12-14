# Brute Force Code & Optimal Code
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int):
        # store the total number of elements in the array.
        n = len(nums)
        # create a set to store the elements currently present inside the sliding window.
        seen = set()
        # initialize the left pointer it represents the starting index of the window.
        left = 0
        # initialize the right pointer it represents the current element being processed.
        right = 0
        # traverse the array using the right pointer.
        while right < n:
            # check whether the distance between the left and right pointers is greater than k if it is greater than k, the previous window contains an element that is too far away from the current index remove the leftmost element to maintain the required sliding window size.
            if abs(left - right) > k:
                # remove the element at the left pointer because it is no longer within the allowed index distance from the current element.
                seen.remove(nums[left])
                # move the left pointer forward to shrink the sliding window.
                left += 1
            # check whether the current element already exists inside the sliding window if it exists, we have found two equal elements whose index difference is at most k.
            if nums[right] in seen:
                # return True because a nearby duplicate exists.
                return True
            # add the current element to the set it can now be compared with upcoming elements.
            seen.add(nums[right])
            # move the right pointer forward to process the next element in the array.
            right += 1
        # if the entire array has been traversed without finding a nearby duplicate, return False.
        return False

# Time Complexity : O(N)
# Space Complexity : O(N)