# Brute Force Code & Optimal Code
class Solution:
    def minSwaps(self, nums):
        # store the number of elements in the original array.
        n = len(nums)
        # handle the circular array create an array twice the length of nums the second copy lets a window cross the end of nums and continue from its beginning.
        temp = [0] * (2 * n)
        for i in range(2 * n):
            # modulo operator wraps the index back to the beginning when i reaches n
            temp[i] = nums[i % n]
        # find the required window size  since nums contains only 0s and 1s, its sum is exactly the number of 1s in the original array if there are K ones, the final group must occupy K consecutive positions in the circular array.
        countones = sum(nums)
        # initialize the sliding window 
        # 1. left boundary of the current window.
        i = 0
        # 2. right boundary of the current window.
        j = 0
        # number of 1s currently inside the window [i, j].
        currcount = 0
        # maximum number of 1s found in any window of length countones.
        maxcount = 0
        # find the window with the most 1s 
        while j < 2 * n:
            # expand the window by including temp[j] if the new element is 1, increase the count if it is 0, the number of ones stays unchanged.
            if temp[j] == 1:
                currcount += 1
            # window includes both endpoints, so its current length is j - i + 1 if the window is larger than countones remove the leftmost element to restore the required size single removal is enough because each iteration adds only one new element.
            if j - i + 1 > countones:
                # if the element leaving the window is 1 subtract 1 from currcount if it is 0, subtracting it changes nothing.
                currcount -= temp[i]
                # move the left boundary one step right.
                i += 1
            # keep the largest number of 1s seen so far before the first full window, the window may be shorter than countones. This is harmless extending it cannot decrease its number of 1s.
            maxcount = max(maxcount, currcount)
            # move the right boundary one step forward.
            j += 1
        # calculate the minimum number of swaps  every candidate group has countones positions the best window already contains maxcount ones therefore, it contains countones - maxcount zeros swap each zero in this window with a one outside the window. Each swap places one more 1 in the group.
        return countones - maxcount

# Time Complexity : O(N)
# Space Complexity : O(N)