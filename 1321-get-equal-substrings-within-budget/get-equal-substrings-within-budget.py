# Brute Force Code & Optimal Code
class Solution:
    def equalSubstring(self, s, t, maxCost):
        # store the length of the strings both strings have the same length.
        n = len(s)
        # store the maximum length of a valid substring.
        maxLen = 0
        # store the total cost of converting the characters in the current window of s into the corresponding characters in t initially, the window is empty, so its cost is 0.
        currCost = 0
        # left boundary of the sliding window.
        i = 0
        # right boundary of the sliding window.
        j = 0
        # expand the window using right pointer 
        while j < n:
            # calculate the cost of changing s[j] into t[j] the absolute difference gives the cost of changing one character into the other add this cost because position j is entering the current sliding window.
            currCost += abs(ord(s[j]) - ord(t[j]))
            # shrink the window if cost exceeds budget a window is valid when currCost <= maxCost if the total conversion cost exceeds maxCost the current window is invalid remove characters from the left until the total conversion cost becomes affordable again.
            while currCost > maxCost:
                # remove the conversion cost associated with position i because it is leaving the current sliding window.
                currCost -= abs(ord(s[i]) - ord(t[i]))
                # move the left boundary one position right.
                i += 1
            # update the maximum valid substring length  after shrinking, the current window [i, j] satisfies the budget constraint its length is: j - i + 1 update maxLen if this valid substring is longer than the previously found substrings.
            maxLen = max(maxLen, j - i + 1)
            # move the right boundary one position forward to process the next pair of characters.
            j += 1
        # return the maximum length of a substring that can be converted within the given budget.
        return maxLen

# Time Complexity : O(N)
# Space Complexity : O(N)