# Brute Force Code & Optimal Code
class Solution:
    def minimumLength(self, s: str) -> int:
        # store the total number of characters in the string.
        n = len(s)
        # Initialize two pointers.
        # 1. i points to the beginning of the remaining string.
        # 2. j points to the end of the remaining string.
        i = 0
        j = n - 1
        # Continue removing characters as long as:
        # 1. left pointer is before the right pointer.
        # 2. characters at both ends are equal.
        # remove matching characters from both ends only when the first and last characters are the same.
        while i < j and s[i] == s[j]:
            # store the character that appears at both ends remove all consecutive occurrences of this character from both the left and right sides.
            ch = s[i]
            # remove matching characters from the left 
            # move the left pointer forward while:
            # 1. left pointer has not crossed the right pointer.
            # 2. current character is equal to ch.
            # this removes all consecutive occurrences of ch from the beginning of the remaining string.
            while i < j and s[i] == ch:
                i += 1
            # remove matching characters from the right 
            # move the right pointer backward while:
            # 1. right pointer has not moved before i.
            # 2. current character is equal to ch.
            # this removes all consecutive occurrences of ch from the end of the remaining string.
            while j >= i and s[j] == ch:
                j -= 1
        # all characters between i and j are still remaining the number of remaining characters is:  j - i + 1 if i > j, all characters have been removed so the expression correctly returns 0.
        return j - i + 1

# Time Complexity : O(N)
# Space Complexity : O(N)
