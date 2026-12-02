# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # store the total length of the input string.
        self.n = 0
    def isPalindrome(self, s: str, l: int, r: int) -> bool:
        # check whether the substring is a palindrome use two pointers to check the substring s[l : r + 1].
        # 1. l starts from the leftmost character.
        # 2. r starts from the rightmost character.
        # continue comparing characters until the pointers meet or cross each other.
        while l < r:
            # compare the characters at the left and right pointers if they are different, the substring cannot be a palindrome therefore, immediately return False.
            if s[l] != s[r]:
                return False
            # characters match, so move the left pointer one position toward the center.
            l += 1
            # move the right pointer one position toward the center.
            r -= 1
        # if the loop finishes without finding any mismatch all corresponding characters matched therefore, the substring is a palindrome.
        return True
    def backtrack(self, s: str, idx: int, curr: list[str], result: list[list[str]]) -> None:
        # base case : check whether idx has reached the length of the string this means that every character of the input string has been included in one of the selected substrings. since every selected substring was checked to be a palindrome, we have found one valid partition.
        if idx == self.n:
            # save a copy of the current partition use copy() because curr is a mutable list that will be modified during backtracking.
            result.append(curr.copy())
            # return because the entire string has been partitioned.
            return
        # try every possible ending index for a substring that starts at the current index idx.
        # loop considers:
        # 1. i = idx       -> substring of length 1
        # 2. i = idx + 1   -> substring of length 2
        # 3. i = idx + 2   -> substring of length 3
        # 4. i = self.n-1  -> substring extending to the end.
        for i in range(idx, self.n):
            # check whether the substring s[idx : i + 1] is a palindrome isPalindrome() compares characters from both ends of this substring.
            if self.isPalindrome(s, idx, i):
                # choose :  extract the palindrome substring from s.
                curr.append(s[idx:i + 1])
                # explore : recursively partition the remaining part of the string pass i + 1 because characters from idx through i have already been included the next substring must therefore start from the next unused character.
                self.backtrack(s, i + 1, curr, result)
                # undo / backtrack :  remove the last selected palindrome substring this restores curr to its previous state.
                curr.pop()
    def partition(self, s: str) -> list[list[str]]:
        # store the total length of the input string.
        self.n = len(s)
        # create a list to store all valid palindrome partitions.
        result = []
        # create a list to store the current partition being constructed by the backtracking algorithm.
        curr = []
        # start the backtracking process from index 0 initially, no characters have been included in the current partition.
        self.backtrack(s, 0, curr, result)
        # return all possible partitions in which every individual substring is a palindrome.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)