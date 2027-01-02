# Brute Force Code & Optimal Code
class Solution:
    # check wheater a characters is vowel 
    def isVowel(self, ch: str) -> bool:
        # check whether the given character belongs to the five English vowels: a, e, i, o, u the 'in' operator returns:
        # 1. True  -> if ch is present in 'aeiou'.
        # 2. False -> otherwise.
        return ch in 'aeiou'
    def countOfSubstrings(self, word: str, k: int) -> int:
        # store the length of the input string.
        n = len(word)
        # intalize vowel frequency dictionary dictionary to maintain the frequency of every vowel inside the current sliding window.
        # 1. keys   = vowels currently present in the window.
        # 2. values = frequency of each vowel.
        # at most five different vowels can be stored.
        mp = {}
        # preprocess next consonant positions  nextCons[i] stores the index of the first consonant appearing strictly after position i if no consonant exists after position i nextCons[i] will contain n.
        nextCons = [0] * n
        # initially, assume that no consonant exists after the end of the string n acts as a sentinel value representing no next consonant found.
        lastConsIdx = n
        # traverse the string from right to left use a reverse traversal because we want to know the next consonant position for every index.
        for i in range(n - 1, -1, -1):
            # first store the closest consonant position that we have encountered to the right.
            nextCons[i] = lastConsIdx
            # check whether the current character is a consonant.
            if not self.isVowel(word[i]):
                # update the closest consonant position this position will be used when processing characters located to its left.
                lastConsIdx = i
        # initalize sliding window 
        # 1. left boundary of the current window.
        i = 0
        # 2. right boundary of the current window.
        j = 0
        # stores the total number of valid substrings.
        count = 0
        # stores the number of consonants inside the window.
        cons = 0
        # expand the window  move the right pointer through the entire string.
        while j < n:
            # get the character entering the current window.
            ch = word[j]
            # if the character is a vowel update its frequency in the dictionary.
            if self.isVowel(ch):
                # increase the frequency of this vowel mp.get(ch, 0) returns its current frequency if the vowel is not present, it returns 0.
                mp[ch] = mp.get(ch, 0) + 1
            else:
                # if the character is not a vowel it must be a consonant increase the consonant count.
                cons += 1
            # shrink if consonats exceed k a valid substring must contain exactly k consonants therefore, we cannot keep a window containing more than k consonants remove characters from the left until the consonant count becomes k or less.
            while cons > k:
                # get the character leaving the current window.
                ch = word[i]
                # if it is a vowel, decrease its frequency.
                if self.isVowel(ch):
                    mp[ch] -= 1
                    # if its frequency becomes zero the vowel is no longer present in the window remove its key so that len(mp) correctly represents the number of distinct vowels.
                    if mp[ch] == 0:
                        del mp[ch]
                else:
                    # consonant is leaving the window therefore, decrease the consonant count.
                    cons -= 1
                # move the left boundary forward.
                i += 1
            # count valid substrings  check whether the current window satisfies both required conditions:
            # condition 1: len(mp) == 5 this means all five distinct vowels are present.
            # condition 2: cons == k this means the window contains exactly k consonants.
            # if both conditions hold, the current window is a valid substring continue shrinking from the left because smaller windows may also be valid.
            while i < n and len(mp) == 5 and cons == k:
                # count all valid right endpoint extensions  find the index of the first consonant appearing strictly after position j if no consonant exists after j idx will be n.
                idx = nextCons[j]
                # current substring word[i:j+1] is valid extend its right boundary through consecutive vowels until the next consonant these extensions remain valid because:
                # 1. adding vowels does not remove any of the five vowels already present.
                # 2. adding vowels does not increase cons.
                # therefore, all endpoints from j through idx-1 produce valid substrings.
                # number of valid endpoints: idx - j add all these valid substrings at once.
                count += idx - j
                # remove the leftmost characters  get the character that is leaving the window.
                ch = word[i]
                # if it is a vowel, decrease its frequency.
                if self.isVowel(ch):
                    mp[ch] -= 1
                    # if its frequency becomes zero this vowel is no longer present.
                    if mp[ch] == 0:
                        del mp[ch]
                else:
                    # if the removed character is a consonant decrease the consonant count.
                    cons -= 1
                # move the left boundary forward this allows us to check whether another smaller window is also valid.
                i += 1
            # Move j forward to include the next character.
            j += 1
        # return the total number of substrings that contain all five vowels and exactly k consonants.
        return count

# Time Complexity : O(N)
# Space Complexity : O(N)