# Brute Force Code & Optimal Code
class Solution:
  def findKthBit(self, n: int, k: int):
    # base case : first string is S1 = "0" therefore when n = 1 only possible characters is "0"
    if n == 1:
      return "0"
    # calculate the length of the current string that is (1 << n) is equivalent to 2^n using bitwise left shift
    length = (1 << n) - 1
    # find the middle position of the current string since the string length is always odd the middle position is (length + 1) // 2 middle characters of every Sn for (n > 1) is always "1" 
    mid = (length + 1) // 2
    # case 1: if k is smaller than the middle position the required character lies in the left half of Sn is exactly S(n - 1) therefore recusively search for the same position k in the previous string S(n - 1)
    if k < mid:
      return self.findKthBit(n - 1, k)
    # case 2: if k is exactly the middle position return "1" directly the middle character is always "1" by the definition of the string construction
    elif k == mid:
      return "1"
    # case 3: if k is greater than the middle position the required character lies in the right half
    else:
      # right half is formed by: 1. taking S(n - 1), 2. reversing it, 3. inverting every bit (0 becomes 1 and 1 becomes 0) so therefore can map the required position in the right half to its corresponding mirrored position in the left half since positions are 1 indexed mirrored_position = length - k + 1
      mirrored_position = length - k + 1
      # recursively find the bit at the mirrored position in the previous string S(n - 1)
      char = self.findKthBit(n - 1, mirrored_position)
      # because the right half is the inverted version of the reversed left half flip the returned bit if the original bit is "0" return "1"
      if char == "0":
        return "1"
      # if the original bit is "1" return "0"
      return "0"

# Time Complexity : O(N)
# Space Complexity : O(N)