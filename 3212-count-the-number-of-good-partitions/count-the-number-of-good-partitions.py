# Brute Force Code & Optimal Code
class Solution:
    def numberOfGoodPartitions(self, nums: List[int]) -> int:
        # modulo value to prevent the result from becoming too large.
        m = 10 ** 9 + 7
        # store the total number of elements in the array.
        n = len(nums)
        # dictionary to store the last occurrence index of every number.
        last_index = {}
        # find the last occurrence of every number in the array.
        for i in range(n):
            # update the last occurrence of nums[i].
            last_index[nums[i]] = i
        # initialize the starting position of the current partition.
        i = 0
        # initialize the ending position of the current partition the first partition must extend at least until the last occurrence of nums[0].
        j = last_index[nums[0]]
        # there is one way to partition the array keeping the entire array as a single partition.
        result = 1
        # traverse the array to identify the boundaries where can safely divide the array.
        while i < n:
            # extend the current partition if nums[i] occurs again at a later index this ensures that all occurrences of every number remain inside the same partition.
            j = max(j, last_index[nums[i]])
            # if i has reached the end of the current partition and another element exists after it, can make a valid cut after index i.
            if i == j and i < n - 1:
                # two choices at this valid boundary:
                # 1. make a cut here.
                # 2. do not make a cut here.
                # therefore, multiply the number of possibilities by 2.
                result = (result * 2) % m
            # move to the next index.
            i += 1
        # return the total number of possible good partitions.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)