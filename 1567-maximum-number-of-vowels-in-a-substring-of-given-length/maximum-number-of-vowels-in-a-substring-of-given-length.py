# Brute Force Code & Optimal Code
class Solution:
    # check whether the given character is a lowercase vowel.
    def isVowel(self, ch: str) -> bool:
        # return True if the character is one of the five lowercase English vowels: a, e, i, o, u otherwise, return False.
        return (ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u')
    def maxVowels(self, s: str, k: int) -> int:
        # store the total number of characters in the string.
        n = len(s)
        # store the maximum number of vowels found in any substring (sliding window) of length exactly k initially, no window has been processed so initialize the maximum count to zero.
        maximum_vowels = 0
        # store the number of vowels present in the current sliding window.
        count = 0
        # initialize the two sliding window pointers.
        # 1. left -> left represents the starting index of the window.
        # 2. right -> right represents the ending index of the window.
        left = 0
        right = 0
        # traverse the string using the right pointer.
        while right < n:
            # include the current character s[right] in the sliding window if it is a vowel, increase the current vowel count.
            if self.isVowel(s[right]):
                count += 1
            # check whether the current window has reached the required size of exactly k characters window size = right - left + 1.
            if right - left + 1 == k:
                # update the maximum vowel count using the number of vowels in the current window keep whichever value is larger: the previous maximum or the current count.
                maximum_vowels = max(maximum_vowels, count)
                # remove the leftmost character from the current window because the next window will start one position to the right if the outgoing character is a vowel decrease the current vowel count.
                if self.isVowel(s[left]):
                    count -= 1
                # move the left pointer forward by one position this removes the previous leftmost character from the sliding window.
                left += 1
            # move the right pointer forward to include the next character in the window.
            right += 1
        # return the maximum number of vowels found in any substring of length exactly k.
        return maximum_vowels

# Time Complexity : O(N)
# Space Complexity : O(N)