# Brute Force Code & Optimal Code
class Solution:
    def countKConstraintSubstrings(self, s: str, k: int, queries: List[List[int]]) -> List[int]:
        # store the length of the input string.
        n = len(s)
        # leftMost[j] stores the smallest valid starting index for a substring ending at index j in other words, every substring s[i:j+1] is valid when i >= leftMost[j].
        leftMost = [0] * n
        # rightMost[j] stores the largest valid ending index for a substring starting at index j. in other words, every substring s[j:i+1] is valid when i <= rightMost[j].
        rightMost = [0] * n
        # calculate leftmost using sliding window initialize the left and right pointers.
        i = 0
        j = 0
        # frequency dictionary to count occurrences of '0' and '1' inside the current sliding window.
        mp = {'0': 0, '1': 0}
        # expand the window by moving j from left to right.
        while j < n:
            # include the current character in the window.
            mp[s[j]] += 1
            # substring is invalid only when both: frequency of '0' > k AND frequency of '1' > k shrink the window from the left until it becomes valid.
            while mp['0'] > k and mp['1'] > k:
                # remove the character at index i from the window.
                mp[s[i]] -= 1
                # move the left boundary forward.
                i += 1
            # after shrinking, i is the smallest valid starting index for a substring ending at j.
            leftMost[j] = i
            # expand the window to include the next character.
            j += 1
        # calculate rightmost using reverse sliding window  reset the frequency dictionary for the reverse traversal.
        mp = {'0': 0, '1': 0}
        # start both pointers at the last index.
        i = n - 1
        j = n - 1
        # move j from right to left.
        while j >= 0:
            # include the current character in the window.
            mp[s[j]] += 1
            # if both character frequencies exceed k the current window is invalid.
            while mp['0'] > k and mp['1'] > k:
                # remove the character at index i.
                mp[s[i]] -= 1
                # move the right boundary of the window leftward.
                i -= 1
            # store the largest valid ending index for a substring starting at j.
            rightMost[j] = i
            # move j to the previous character.
            j -= 1
        # calculate the number of valid substrings ending at every index  tempValidSubstr[j] represents the number of valid substrings ending at index j.
        tempValidSubstr = [0] * n
        for j in range(n):
            # every starting position from leftMost[j] to j creates a valid substring ending at j.
            # number of such positions = j - leftMost[j] + 1.
            tempValidSubstr[j] = j - leftMost[j] + 1
        # bulid prefix sum array  cumSum[j] stores the total number of valid substrings ending at indices 0, 1, 2, ..., j.
        cumSum = [0] * n
        # initialize the prefix sum using the first position.
        cumSum[0] = tempValidSubstr[0]
        # calculate the remaining prefix sums.
        for i in range(1, n):
            # previous prefix sum + valid substrings ending at i.
            cumSum[i] = cumSum[i - 1] + tempValidSubstr[i]       
        # store the answer for every query.
        result = []
        # each query contains a starting index and ending index.
        for query in queries:
            # extract the query boundaries.
            low = query[0]
            high = query[1]
            # find the last index up to which substrings starting at low remain valid cannot go beyond high because the query is restricted to the range [low, high].
            validRightIdx = min(high, rightMost[low])
            # calculate the number of positions in the first valid portion of the query.
            length = validRightIdx - low + 1
            # count all valid substrings completely inside this first portion for a segment of length L, the number of possible substrings is: L * (L + 1) // 2.
            tempResult = length * (length + 1) // 2
            # for ending positions after validRightIdx every valid substring ending at that position must start after low.
            # 1. cumSum[high] - cumSum[validRightIdx] gives the total number of these valid substrings.
            tempResult += cumSum[high] - cumSum[validRightIdx]
            # store the answer for the current query.
            result.append(tempResult)
        # return answers for all queries.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)