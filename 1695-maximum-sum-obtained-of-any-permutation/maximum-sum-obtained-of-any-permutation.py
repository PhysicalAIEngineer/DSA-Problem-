# Brute Force Code & Optimal Code
class Solution:
    def maxSumRangeQuery(self, nums: list[int], requests: list[list[int]]) -> int:
        # total number of elements in nums
        n = len(nums)
        # modulo contant required by the problem the final answer can be very large
        m = 10 ** 9 + 7
        # create diffrence array of size n intially every position is included in zero requests after calculting the prefix sum events[i] will represents the total number of requests that include index i
        events = [0] * n
        # bulid the diffrence array rach request [start, end ] represents an inclusive range of indices every index from start to end contributes one addtional occurence of its assigned number instend of updating every index in the range use diffrence array to update only the boundaries 
        for request in requests:
            # starting index of the current request
            start = request[0]
            # endind index of the current request both start and end are inclusive
            end = request[1]
            # increase the frequency contribution by 1 starting from index start
            events[start] += 1
            # stop this request contribution immediately after index end check the boundary to avoid accessing an index outside the diffrence array if end is the last index no subtraction is necesaary because the range extends to the end of the array
            if end + 1 < n:
                events[end + 1] -= 1
        # calculate the prefix sum convert the diffrence array into the actual frequency array after this loop: events[i] = number of requests that include index i so, first element alredy contains its correct frequency so start from index i
        for i in range(1, n):
            # add the cummulative contribution from the previous index to the current index
            events[i] += events[i - 1]
        # sor both arrays in desending order to maximize the total sum assign the largest number to the index with the highest frequency similary assign the second largest number to the index with the second highest frequency this is greedy startegy based on the rearrangement inequality sort nums from largest to smallest original order does not matter because the problems allows us to rearrange nums
        nums.sort(reverse=True)
        # sort the frequencies from largest to smallest only need the frequencies not their original indices because can assign any number to any index
        events.sort(reverse=True)
        # store the maximum possible sum
        result = 0
        # pair each number with the corresponding frequency since both array are sorted in decending orders :
        # 1. nums[0] * events[0] -> largest contribution
        # 2. nums[1] * events[1] -> next paired contribution
        # number of appearing if requests contributes number to the final sum
        for i in range(n):
            # calculate the contribution of nums[i]
            contribution = nums[i] * events[i]
            # add the contribution to the answer apply modulo to keep the result within the required ranges 
            result = (result + contribution) % m
        # return the maximum possible sum modulo m
        return result   
        
# Time Complexity : O(N)
# Space Complexity : O(N)