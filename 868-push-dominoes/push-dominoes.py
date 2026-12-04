# Brute Force Code & Optimal Code
class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        # add sentinel dominoes at both ends of the original string.
        # 1. "L" is added to the beginning.
        # 2. "R" is added to the end.
        s = "L" + dominoes + "R"
        # store the total length of the modified string including the two sentinel characters.
        n = len(s)
        # create a list to build the final arrangement of dominoes append the already-determined groups of dominoes to this list and join them at the end.
        result = []
        # Initialize two pointers.
        # 1. left points to the previous non-standing domino meaning a domino that is either "L" or "R".
        # 2. right points to the next position we are examining to find the next non-standing domino.
        left = 0
        right = 1
        # traverse the modified string using the right pointer.
        while right < n:
            # if the current domino is standing upright (".") it does not provide a pushing force move right forward until we find a domino that has already been pushed either left or right.
            if s[right] == ".":
                # move to the next position.
                right += 1
                # skip the remaining statements in this iteration and continue searching for a non-dot character.
                continue
            # at this point, both s[left] and s[right] are non-dot characters ("L" or "R") calculate the number of standing dominoes located between these two boundary dominoes.
            middle_length = right - left - 1
            # append the left boundary domino to the result but only if it is not the artificial left sentinel first character of s is the added sentinel "L".
            if left > 0:
                result.append(s[left])
            # both boundaries push in the same directions  if both boundary dominoes are the same: L . . . L or  R . . . R every standing domino between them eventually falls in that same direction.
            if s[left] == s[right]:
                # append middle_length copies of the direction for example: R . . . R becomes: R R R R R
                result.append(s[left] * middle_length)
            # forces push away from each other if the left boundary is "L" and the right boundary is "R", the forces push away from the middle: L . . . R left force pushes dominoes toward the left & right force pushes dominoes toward the right therefore, neither force causes the middle dominoes to fall.
            elif s[left] == "L" and s[right] == "R":
                # all dominoes between the boundaries remain upright.
                result.append("." * middle_length)
            # case 3: forces push toward each other  the remaining possibility is: R . . . L the left boundary pushes toward the right and  right boundary pushes toward the left therefore: left half falls toward the right ("R") and right half falls toward the left ("L") if the number of middle dominoes is odd the exact middle domino remains upright.
            else:
                # add the first half of the middle dominoes as "R" middle_length // 2 gives the number of dominoes that fall toward the right.
                result.append("R" * (middle_length // 2) +
                    # if the number of middle dominoes is odd one domino remains standing in the middle middle_length % 2 is: 0 when the length is even. and 1 when the length is odd.
                    "." * (middle_length % 2) +
                    # add the remaining half as "L" these dominoes fall toward the left.
                    "L" * (middle_length // 2)
                )
            # current right boundary becomes the new left boundary finished processing everything between the previous left boundary and the current right boundary.
            left = right
            # move right forward to search for the next non-standing domino.
            right += 1
        # convert the list of result fragments into one final string.
        return "".join(result)

# Time Complexity : O(N)
# Space Complexity : O(N)