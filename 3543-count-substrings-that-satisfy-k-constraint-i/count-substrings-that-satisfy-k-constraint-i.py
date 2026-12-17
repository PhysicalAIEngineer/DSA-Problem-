# Brute Force Code & Optimal Code
class Solution:
    def countKConstraintSubstrings(self, s, k):
        # store the length of the binary string.
        n = len(s)
        # store the total number of valid substrings.
        result = 0
        # count the number of 0s and 1s in the current window.
        count0 = 0
        count1 = 0
        # left and right boundaries of the sliding window.
        i = 0
        j = 0
        # expand the window by moving the right pointer.
        while j < n:
            # include s[j] in the current window update the count of the character that entered.
            if s[j] == '0':
                count0 += 1
            else:
                count1 += 1
            # window is valid if count0 <= k OR count1 <= k therefore, it is invalid only when count0 > k AND count1 > k keep removing characters from the left until at least one count is <= k.
            while count0 > k and count1 > k:
                # remove s[i] from the character counts because it is leaving the window.
                if s[i] == '0':
                    count0 -= 1
                else:
                    count1 -= 1
                # move the left boundary one position right.
                i += 1
            # window [i, j] is now valid every substring ending at j and starting at an index from i through j is also valid the number of possible starting indices is j - i + 1 add all these substrings to the total.
            result += (j - i + 1)
            # move the right boundary one position right.
            j += 1
        # return the total number of valid substrings.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)