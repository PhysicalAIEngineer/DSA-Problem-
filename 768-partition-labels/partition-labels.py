# Brute Force Code & Optimal Code
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # store the total number of characters in the string.
        n = len(s)
        # list to store the size of each partition.
        result = []
        # store last occurrence index of every lowercase English character.
        last_occurence = [-1] * 26
        # traverse the string to find the last occurrence of every character.
        for i in range(n):
            # convert the current character into an index between 0 and 25.
            index = ord(s[i]) - ord('a')
            # update the last occurrence of this character since traverse from left to right the final stored index will be its last occurrence.
            last_occurence[index] = i
        # initalize pointers 
        # 1. current_index represents the position currently being examined in the string.
        current_index = 0
        # 2. partition_start represents the starting index of the current partition.
        partition_start = 0
        # partition_end represents the farthest index that the current partition must reach initially, the partition starts at index 0 so its ending index is also initialized to 0.
        partition_end = 0
        # traverse the string to identify valid partition boundaries.
        while current_index < n:
            # find the last occurrence of the current character the current partition must extend at least until this position so that all occurrences of this character remain inside the same partition
            partition_end = max(partition_end, last_occurence[ord(s[current_index]) - ord('a')])
            # if the current index reaches partition_end every character encountered in this partition has its last occurrence within the current partition therefore, we can safely finish this partition.
            if current_index == partition_end:
                # calculate the size of the completed partition add 1 because both partition_start and partition_end are included in the partition.
                result.append(partition_end - partition_start + 1)
                # start the next partition immediately after the ending index of the current partition.
                partition_start = partition_end + 1
            # move to the next character in the string.
            current_index += 1
        # return the sizes of all partitions.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)