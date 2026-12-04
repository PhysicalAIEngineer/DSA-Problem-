# Brute Force Code & Optimal Code
class Solution:
    # helper function : check whether a character is a vowel 
    def isVowel(self, ch):
        # check whether the given character is present in the set of English vowels both lowercase and uppercase vowels are included return True if ch is a vowel otherwise, return False.
        return ch in {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}
    # main function : reverse vowels 
    def reverseVowels(self, s: str):
        # convert the input string into a list of characters.
        character = list(s)
        # store the total number of characters in the list.
        n = len(character)
        # inititalize two pointers 
        # 1. initialize the left pointer at the first index this pointer moves from left to right to find vowels.
        left = 0
        # 2. initialize the right pointer at the last index this pointer moves from right to left to find vowels.
        right = n - 1
        # two pointer approach:  continue processing while the left pointer
        # is strictly before the right pointer once the pointers meet or cross each other all required vowel swaps have been completed.
        while left < right:
            # case 1 : left pointer is not at a vowel 
            # check whether the character at the left pointer is not a vowel. if it is a consonant or another non-vowel character it does not need to be swapped.
            if not self.isVowel(character[left]):
                # move the left pointer one position forward to search for the next vowel.
                left += 1
            # case 2 : right pointer is not at a vowel 
            # this condition is checked only if the first condition is false. if the character at the right pointer is not a vowel move the right pointer toward the left.
            elif not self.isVowel(character[right]):
                # move the right pointer one position backward to search for the previous vowel.
                right -= 1
            # case 3: both pointer are at vowels 
            # if execution reaches here, both characters at the left and right pointers are vowels swap these two vowels so that their positions are reversed.
            else:
                character[left], character[right] = (character[right], character[left])
                # after swapping, move the left pointer one position toward the center.
                left += 1
                # move the right pointer one position toward the center.
                right -= 1
        # return the modified string convert the modified list of characters back into a string using join() the vowels are now reversed, while all other characters remain in their original relative positions.
        return "".join(character)

# Time Complexity : O(N)
# Space Complexity : O(N)