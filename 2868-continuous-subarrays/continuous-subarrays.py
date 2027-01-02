# Brute Force Code & Optimal Code
from collections import defaultdict
class Solution:
    def continuousSubarrays(self, nums: List[int]) -> int:
        # store the total number of elements in the array.
        n = len(nums)
        # intalize frequency dictionary to maintain the frequency of every distinct number inside the current sliding window.
        # 1. keys   = numbers present in the current window.
        # 2. values = frequency of those numbers.
        # defaultdict(int) automatically initializes a missing key with frequency 0.
        mp = defaultdict(int)
        # intalize sliding window 
        # 1. i represents the left boundary of the window.
        i = 0
        # 2. j represents the right boundary of the window.
        j = 0
        # stores the total number of valid subarrays.
        count = 0
        # expand the window  move j through the array until every element has been processed.
        while j < n:
            # include nums[j] in the current window increase its frequency because this element has just entered the sliding window.
            mp[nums[j]] += 1
            # check wheater the window is valid 
            # 1.  max(mp) gives the largest distinct number currently present in the window.
            # 2. min(mp) gives the smallest distinct number currently present in the window.
            # valid window must satisfy: maximum - minimum <= 2 if the difference becomes greater than 2 the current window is invalid therefore, shrink it from the left until the condition becomes valid again.
            while max(mp) - min(mp) > 2:
                # remove nums[i] from the current window decrease its frequency because the leftmost element is no longer part of the window.
                mp[nums[i]] -= 1
                # if its frequency becomes zero, this number no longer exists in the current window delete the key to ensure max(mp) and min(mp) consider only numbers actually in the window.
                if mp[nums[i]] == 0:
                    del mp[nums[i]]
                # move the left boundary forward.
                i += 1
            # count valid subarrays nums[i:j+1] is a valid window every subarray ending at j and starting from any index between i and j is also valid.
            # these subarrays are:
            # nums[j:j+1]
            # nums[j-1:j+1]
            # nums[j-2:j+1]
            # ...
            # nums[i:j+1]
            # total number of valid subarrays ending at j: j - i + 1
            count += j - i + 1
            # move right pointers move j forward to include the next element in the sliding window.
            j += 1
        # Return the total number of valid continuous subarrays
        # found throughout the traversal.
        return count

# Time Complexity : O(N)
# Space Complexity : O(N)