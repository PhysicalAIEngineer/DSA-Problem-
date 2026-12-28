# Brute Force Code & Optimal Code
class Solution:
    def findDuplicate(self, nums):
        # initialize both slow and fast pointers at nums[0] each array value as the next index to visit this creates a linked-list-like structure where: current index -> nums[current index] because the array contains n + 1 elements and every value is between 1 and n, at least one value must be repeated this repetition creates a cycle in the structure.
        slow = nums[0]
        fast = nums[0]
        # move the slow pointer by one step.
        slow = nums[slow]
        # move the fast pointer by two steps.
        fast = nums[nums[fast]]
        # detect the cycle continue moving the pointers until they meet.
        # 1. slow pointer moves one step at a time.
        # 2. fast pointer moves two steps at a time.
        # if a cycle exists, the fast pointer will eventually catch up with the slow pointer inside the cycle.
        while slow != fast:
            # move slow pointer by one step.
            slow = nums[slow]
            # move fast pointer by two steps.
            fast = nums[nums[fast]]
        # find the entrance of the cycle reset the slow pointer to the starting position the fast pointer remains at the meeting point.
        slow = nums[0]
        # move both pointers one step at a time the distance from the starting position to the cycle entrance is equal to the distance from the meeting point to the cycle entrance when measured along the cyclc therefore, the two pointers will meet exactly at the entrance of the cycle.
        while slow != fast:
            # move slow pointer by one step.
            slow = nums[slow]
            # move fast pointer by one step.
            fast = nums[fast]
        # cycle entrance corresponds to the duplicate number.
        return slow

# Time Complexity : O(N)
# Space Complexity : O(N)