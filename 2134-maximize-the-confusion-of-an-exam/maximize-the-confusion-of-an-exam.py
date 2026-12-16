# Brute Force Code & Optimal Code
class Solution:
    def maxConsecutiveAnswers(self, answerkey: str, k: int) -> int:
        # store the maximum valid window length found so far initialize it with k because can always flip at most k characters in a sufficiently long string this also gives 0 when k = 0.
        result = k
        # dictionary to store the frequency of "T" and "F" inside the current sliding window.
        # 1. frequency["T"] = number of T characters in the window.
        # 2. frequency["F"] = number of F characters in the window.
        frequency = {}
        # initialize the left pointer it represents the starting index of the current window.
        left = 0
        # traverse the string using the right pointer each iteration expands the window by one character.
        for right in range(len(answerkey)):
            # get the character entering the sliding window.
            current = answerkey[right]
            # increase the frequency of the current character if the character is not present in the dictionary its initial frequency is 0.
            frequency[current] = frequency.get(current, 0) + 1
            # calculate the minimum number of flips required to make the current window contain identical answers.
            # 1. to make the entire window "T", we must flip all F's.
            # 2. to make the entire window "F", we must flip all T's.
            # therefore, the minimum number of flips required is min(frequency["T"], frequency["F"]) if this value exceeds k, the window is invalid.
            while min(frequency.get("T", 0), frequency.get("F", 0)) > k:
                # remove the leftmost character from the window because it is no longer part of the valid window decrease its frequency by 1.
                frequency[answerkey[left]] -= 1
                # move the left pointer forward this shrinks the sliding window from the left.
                left += 1
            # current window is now valid because it requires at most k flips to make all answers identical calculate its length: right - left + 1 update result if this window is longer than the maximum valid window found previously.
            result = max(result, right - left + 1)
        # return the maximum number of consecutive identical answers that can be obtained using at most k flips.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)