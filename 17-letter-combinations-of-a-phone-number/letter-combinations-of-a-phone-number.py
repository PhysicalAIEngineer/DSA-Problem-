# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # sreate a list to store all possible letter combinations.
        self.result = []
    def solve(self, idx: int, digits: str, temp: str, mp: dict[str, str]) -> None:
        # base case : check whether we have processed all the digits idx represents the index of the digit currently being processed if idx becomes equal to len(digits), it means that every digit has been processed and a character has been selected for each digit therefore, temp contains one complete letter combination.
        if idx >= len(digits):
            # add the complete combination to the result list strings in Python are immutable, so appending temp stores its current value safely.
            self.result.append(temp)
            # stop this recursive call because the combination is complete.
            return
        # get the curretn digit and its mapped characters digit at the current index.
        ch = digits[idx]
        # look up all characters associated with the current digit.
        str_value = mp[ch]
        # iterate through every character mapped to the current digit each character creates a different recursive branch.
        for i in range(len(str_value)):
            # do : choose characters append the current character to the combination this represents choosing one possible letter for the current digit.
            temp += str_value[i]
            # explore : process the next digits recursively process the next digit idx + 1 moves to the next position in digits updated temp contains all characters selected so far, while mp provides the digit-to-letter mapping recursive call continues until every digit has contributed one character to the combination.
            self.solve(idx + 1, digits, temp, mp)
            # undo backtrack: remove the last character that was added this restores temp to its previous state.
            temp = temp[:-1]
    def letterCombinations(self, digits: str) -> list[str]:
        # handle empty input handle if the input contains no digits, there are no letter combinations to generate return an empty list immediately.
        if len(digits) == 0:
            return []
        # inititalize the result reset the result list for the current function call this is important because self.result is an instance variable resetting it prevents combinations from a previous call from appearing in the current answer.
        self.result = []
        # create the digit to letter mappping hashmap that maps each phone keypad digit to its corresponding lowercase English letters.
        mp = {'2': "abc", '3': "def", '4': "ghi", '5': "jkl", '6': "mno", '7': "pqrs", '8': "tuv", '9': "wxyz"}
        # initalize the current combination create an empty string to build one combination at a time.
        temp = ""
        # start processing from index 0, which represents the first digit in the input string recursive function will generate every possible combination by trying all mapped letters.
        self.solve(0, digits, temp, mp)
        # return the list containing all generated combinations.
        return self.result

# Time Complexity : O(N)
# Space Complexity : O(N)