# Brute Force Code & Optimal Code 
class Solution:
    # find the starting index of the lexicographically largest suffix this function finds the starting index of the lexicographically largest suffix without explicitly generating and sorting all possible suffixes.
    def bestStartingPoint(self, word: str, n: int) -> int:
        # store the starting index of the suffix that is currently considered the lexicographically largest.
        i = 0
        # store the starting index of the next suffix that want to compare with the current best suffix initially, compare the suffix starting at index 1 with the suffix starting at index 0.
        j = 1
        # continue comparing suffixes until all possible starting positions have been processed.
        while j < n:
            # initialize the offset used to compare characters of the two suffixes k = 0 means we start by comparing the first character of both suffixes.
            k = 0
            # skip matching characters compare the characters of the two suffixes at the same relative position word[i + k] belongs to the current best suffix and word[j + k] belongs to the candidate suffix. continue while:
            # 1. candidate suffix has not reached the end.
            # 2. corresponding characters are equal.
            while j + k < n and word[i + k] == word[j + k]:
                # move to the next character in both suffixes.
                k += 1
            # determine which suffix is larger if j + k < n, the candidate suffix still has a character available for comparison compare the first pair of characters that differ if word[j + k] is greater than word[i + k] the suffix starting at j is lexicographically larger than the suffix starting at i.
            if j + k < n and word[j + k] > word[i + k]:
                # candidate suffix is better update i to make j the new best starting index.
                i = j
                # move j forward to examine the next candidate.
                j += 1
            # otherwise, the current best suffix is at least as good as the candidate suffix.
            else:
                # skip all candidate starting positions that have already been ruled out by this comparison k characters matched, and the next character determined which suffix was larger therefore, advance j by k + 1 positions.
                j = j + k + 1
        # return the starting index of the lexicographically largest suffix.
        return i
    def answerString(self, word: str, numFriends: int) -> str:
        # store the total number of characters in the input string.
        n = len(word)
        # if there is only one friend, the entire string is placed into the box there is no need to split the string.
        if numFriends == 1:
            return word
        # find the best starting index of the lexicographically largest suffix of the input string this gives us the best possible starting position for the substring
        start = self.bestStartingPoint(word, n)
        # calculate the maximum allowed length when the string is divided among numFriends friends each friend must receive at least one character therefore, if one friend receives a substring of length L the remaining numFriends - 1 friends must receive at least one character each so the maximum possible length of one substring is n - (numFriends - 1) this is the maximum number of characters that can be assigned to a single friend in a valid split.
        longest_possible_length = n - (numFriends - 1)
        # determine the actual substring length calculate how many characters are available from the selected starting index to the end n - start gives the remaining length of the suffix so cannot take more characters than either: 1. maximum length allowed by the split & 2. number of characters remaining in the suffix therefore, take the minimum of these two values.
        characters_to_take = min(longest_possible_length, n - start)
        # return the answer  extract the substring starting at 'start' and containing 'characters_to_take' characters.
        return word[start:start + characters_to_take]

# Time Complexity : O(N)
# Space Complexity : O(N)