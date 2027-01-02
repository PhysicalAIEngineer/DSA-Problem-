# Brute Force Code & Optimal Code
class Solution:
    def numberOfAlternatingGroups(self, colors: List[int], k: int) -> int:
        # store the original length of the circular array.
        n = len(colors)
        # extend the circular array  need to handle groups that cross the boundary between the last and first elements of the array to simulate circular traversal, append the first k-1 elements to the end of the original array.
        N = n + (k - 1)
        # append the first k-1 elements to the array.
        for i in range(k - 1):
            colors.append(colors[i])
        # initalize sliding window stores the total number of valid alternating groups of length exactly k.
        result = 0
        # left boundary of the current alternating window.
        i = 0
        # right boundary of the current alternating window start from index 1 because we need at least two elements to compare adjacent colors
        j = 1
        # traverse the extended array continue until the right pointer reaches the end of the extended array.
        while j < N:
            # check wheater alternation is broken  for an alternating group, adjacent elements must always have different colors if colors[j] == colors[j-1], the current alternating sequence is broken.
            if colors[j] == colors[j - 1]:
                # start a new alternating sequence from j the current element can become the first element of a new potential group.
                i = j
                # move the right pointer forward.
                j += 1
                # skip the remaining operations in this iteration because the previous window was invalidated.
                continue
            # check the current window length  if the current sequence contains exactly k consecutive alternating elements, we have found one valid group window length = j - i + 1
            if j - i + 1 == k:
                # count the valid alternating group.
                result += 1
                # move the left pointer forward by one this allows overlapping groups to be counted moving i forward allows us to find the next overlapping group.
                i += 1
            # expand the window move the right pointer forward to examine the next adjacent pair of colors.
            j += 1
        # return the total number of alternating groups of length k found in the circular array.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)