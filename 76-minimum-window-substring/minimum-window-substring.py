# Brute Force Code & Optimal Code
class Solution:
    def minWindow(self, s, t):
        # store the length of the input string s.
        n = len(s)
        # frequency map to store the required frequency of every character present in string t.
        mp = {}
        # Count the frequency of each character in t.
        for ch in t:
            mp[ch] = mp.get(ch, 0) + 1
        # store the total number of characters that are still required to form a valid window count characters, including duplicates.
        requiredCount = len(t)
        # initialize the two pointers of the sliding window.
        # i = left boundary of the current window.
        # j = right boundary of the current window.
        i = 0
        j = 0
        # store the starting index of the smallest valid window.
        minStart = 0
        # store the length of the smallest valid window found initialize it with infinity because no valid window has been found yet.
        minWindow = float('inf')
        # expand the sliding window by moving the right pointer.
        while j < n:
            # get the character entering the current window.
            ch_j = s[j]
            # check whether this character is still required positive frequency means we still need this character to satisfy the frequency requirement if its frequency is zero or negative already have enough copies of this character.
            if mp.get(ch_j, 0) > 0:
                # obtained one required character therefore, decrease the number of characters still needed.
                requiredCount -= 1
            # decrease the frequency of the character entering the window a negative frequency means the window contains extra copies of this character not present in t also gets a negative frequency because its initial frequency is zero.
            mp[ch_j] = mp.get(ch_j, 0) - 1
            # if requiredCount becomes zero, the current window contains all characters required by t. now try to shrink the window from the left to obtain the smallest possible valid window.
            while requiredCount == 0:
                # calculate the current window length both i and j are included in the window.
                currentLength = j - i + 1
                # if the current valid window is smaller than the previously recorded minimum window update the answer.
                if minWindow > currentLength:
                    # store the new minimum window length.
                    minWindow = currentLength
                    # store the starting index of this window.
                    minStart = i
                # get the character that is about to leave the current window.
                ch_i = s[i]
                # restore its frequency because this character is being removed from the sliding window increasing the frequency moves it closer to the number of copies required by t.
                mp[ch_i] = mp.get(ch_i, 0) + 1
                # check whether removing this character makes the current window invalid if its frequency becomes positive, the window no longer contains enough copies of this character to satisfy the requirement.
                if mp[ch_i] > 0:
                    # one required character is now missing increase requiredCount to indicate that the current window is no longer valid.
                    requiredCount += 1
                # move the left pointer forward to shrink the current window.
                i += 1
            # move the right pointer forward to include the next character in the sliding window.
            j += 1
        # if minwindow is still infinity, no valid window containing all characters of t was found.
        if minWindow == float('inf'):
            # return an empty string when no valid window exists.
            return ""
        # extract and return the minimum window substring start at minStart and take minWindow characters.
        return s[minStart:minStart + minWindow]

# Time Complexity : O(N)
# Space Complexity : O(N)