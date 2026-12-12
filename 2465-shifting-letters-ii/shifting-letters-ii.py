# Brute Force Code & Optimal Code
class Solution:
    def shiftingLetters(self, s: str, shifts: list[list[int]]) -> str:
        # total number of characters in the strings
        n = len(s)
        # create diffrence array of size n so diff[i] represents the changes in the shift count beginning at index i 
        # 1. positive values represents forward shiftts
        # 2. negative values represents backward shifts
        # instend of updating every characters in range update only the range boundaries
        diffrence_array = [0] * n
        # populate the diffrence array process every shift operation each shift contains 
        # 1. shift[0] -> starting index of the range 
        # 2. shift[1] -> ending index of the range
        # 3. shift[2] -> direction of the shift
        # 4. direction == 1 means shift characters forward
        # 5. direction == 0 means shift characters backward
        for shift in shifts:
            # extract the starting index of the range
            start = shift[0]
            # extract the ending index of the range
            end =  shift[1]
            # extract the direction of the shift
            direction = shift[2]
            # forward shift
            if direction == 1:
                # start adding one forward shift from the beginning of the range
                diffrence_array[start] += 1
                # if an index exists immediately after the ending index subtract one there this cancels the effect of this range update beyond the ending index therefore this shift affect only the range [start, end]
                if end + 1 < n:
                    diffrence_array[end + 1] -= 1
            # backward shift
            else:
                # start adding one backward shift from the beginning of the range backward shift is represented by -1
                diffrence_array[start] -= 1
                # cancel the backward shift immediately after the ending index since previously subtracted one add one here to stop its effect
                if end + 1 < n:
                    diffrence_array[end + 1] += 1
        # compute prefix sum convert the diffrence array into the actual net shift count for every characters after this operation diffrence[i] represents the total forward or backward shifts that must be applied to s[i]
        for i in range(1, n):
            # add the accumutaled shift count from the previous index this carries the effects of all earliers range updates into the current index
            diffrence_array[i] += diffrence_array[i - 1]
        # apply shift to the string create list to store the shifted characters a list allow to append characters efficiently join the characters at the end
        result = []
        # process every characters in the original string
        for i in range(n):
            # reduce the net shift count modulo 26 so english alphabets contains 26 letters therefore shifting by 26 positions brings characters back to its original position
            shift = diffrence_array[i] % 26
            # convert the current characters into numerical position between 0 and 25
            character_position = ord(s[i]) - ord("a")
            # apply the calculated shift to the character modulo 26 handles circular movement moving forward from "z" return to "a"
            new_position = (character_position + shift) % 26
            # convert the new numerical position back into its corresponding lower case characters
            new_character = chr(new_position + ord("a"))
            # append the shifted characters to the result list
            result.append(new_character)
        # combine all shifted characters into one string and return the final answer
        return "".join(result)

# Time Complexity : O(N)
# Space Complexity : O(N)