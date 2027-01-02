# Brute Fore Code & Optimal Code
class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        # store the total length of the string.
        n = len(s)
        # count total occurrrence of each characters these variables store the total occurrences of 'a', 'b', and 'c' in the original string.
        count_a = 0
        count_b = 0
        count_c = 0
        # traverse the complete string and count each character.
        for ch in s:
            if ch == 'a':
                count_a += 1
            elif ch == 'b':
                count_b += 1
            else:
                # since the problem guarantees that the string contains only 'a', 'b', and 'c', the remaining character must be 'c'.
                count_c += 1
        # check wheater the task is possible need at least k occurrences of every character if even the entire string does not contain k occurrences of one character, it is impossible to take the required characters.
        if count_a < k or count_b < k or count_c < k:
            return -1
        # initalize sliding window 
        # 1. i represents the left boundary of the window.
        i = 0
        # 2. j represents the right boundary of the window.
        j = 0
        # stores the maximum length of a valid window that we can leave untouched.
        notDeletedWindowSize = 0
        # expand the window move j through every character in the string.
        while j < n:
            # include s[j] in our current window remember:
            # 1. characters inside the window are NOT taken.
            # 2. characters outside the window ARE taken.
            # therefore, when a character enters the window subtract it from the available outside count.
            if s[j] == 'a':
                count_a -= 1
            elif s[j] == 'b':
                count_b -= 1
            elif s[j] == 'c':
                count_c -= 1
            # shrink the window if it becomes invalid  the window is invalid if any available outside character count becomes smaller than k in other words, cannot take enough occurrences of every character from the two ends move i forward until the window becomes valid.
            while i <= j and (count_a < k or count_b < k or count_c < k):
                # remove s[i] from the current window this character is now outside the window again therefore, it becomes available to be taken from the left or right side.
                if s[i] == 'a':
                    count_a += 1
                elif s[i] == 'b':
                    count_b += 1
                else:
                    count_c += 1
                # move the left boundary one position forward.
                i += 1
            # update the maximum valid window length  at this point, the current window is valid its length is: j - i + 1 keep the largest valid window found so far.
            notDeletedWindowSize = max(notDeletedWindowSize, j - i + 1)
            # move the right boundary forward to include the next character in the window.
            j += 1
        # calculate the minimum characters to take want to keep the longest valid middle substring everything outside this window must be taken from the beginning and/or end of the string.
        # minimum characters to take = total string length - maximum window length.
        return n - notDeletedWindowSize

# Time Complexity : O(N)
# Space Complexity : O(N)