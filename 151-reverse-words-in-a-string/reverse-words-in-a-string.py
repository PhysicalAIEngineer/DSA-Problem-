# Brute Force Code & Optimal Code
class Solution:
    def reverseWords(self, s: str):
        # remove all leading and trailing whitespace characters from the input string strip() removes whitespace from both ends of the string it does not remove spaces between words
        s = s.strip()
        # split the string and into individual words
        words = s.split()
        # reverse the order of the words 
        words.reverse()
        # join the reversed words all words into a single string.
        return " ".join(words)

# Time Complexity : O(N)
# Space Complexity : O(N)
