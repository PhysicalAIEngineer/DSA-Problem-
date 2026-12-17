# Brute Force Code & Optimal Code
class Solution:
    # helper function : count subarray with at most k distinct elments
    def slidingWindow(self, nums, k):
        # frequency map: mp[x] stores the number of occurrences of element x inside the current sliding window the number of distinct elements in the window is equal to len(mp), because we remove elements from the map whenever their frequency becomes 0.
        mp = {}
        # store the total number of elements in nums.
        n = len(nums)
        # left boundary of the sliding window.
        i = 0
        # right boundary of the sliding window.
        j = 0
        # store the total number of subarrays containing at most k distinct elements.
        count = 0
        # expand the window using right pointers 
        while j < n:
            # include nums[j] in the current window increase its frequency by 1 if nums[j] is not already present in the map its initial frequency is 0.
            mp[nums[j]] = mp.get(nums[j], 0) + 1
            # shrink the window if it has too many distinct elements a valid window can contain at most k distinct elements len(mp) gives the number of distinct elements because every key in mp has a positive frequency if len(mp) > k, the current window is invalid keep removing elements from the left until the number of distinct elements becomes <= k.
            while len(mp) > k:
                # remove one occurrence of nums[i] from the current window decrease its frequency by 1.
                mp[nums[i]] -= 1
                # if its frequency becomes 0, that element no longer exists inside the current window remove its key from the frequency map this is important because len(mp) must represent the actual number of distinct elements in the current window.
                if mp[nums[i]] == 0:
                    del mp[nums[i]]
                # move the left boundary one position right.
                i += 1
            # count valid subarray ending at j  after shrinking, the current window [i, j] contains at most k distinct elements every subarray ending at j and starting at any position from i through j is also valid these subarrays are:
            # 1. nums[j:j+1]
            # 2. nums[j-1:j+1]
            # ...
            # 3. nums[i:j+1]
            # number of these subarrays is: j - i + 1 add all of them to the total count.
            count += (j - i + 1)
            # move the right boundary forward.
            j += 1
        # return the total number of subarrays containing at most k distinct elements.
        return count
    def subarraysWithKDistinct(self, nums, k):
        # subarray containing exactly k distinct elements must be included among the subarrays containing at most k distinct elements.
        return self.slidingWindow(nums, k) - self.slidingWindow(nums, k - 1)

# Time Complexity : O(N)
# Space Complexity : O(N)