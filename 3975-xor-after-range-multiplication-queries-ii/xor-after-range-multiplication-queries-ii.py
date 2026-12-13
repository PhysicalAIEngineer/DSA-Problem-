# Brute Force Code & Optimal Code
import math
class Solution:
    def __init__(self):
        # modulo value used to prevent numbers from becoming too large perform all multiplication operations modulo M. where M = 10^9 + 7 is a prime number.
        self.M = 10**9 + 7
    # binary exponentiation 
    def power(self, a: int, b: int) -> int:
        # base case : any nonzero number raised to the power 0 is 1 this also provides the stopping condition for the recursive binary exponentiation.
        if b == 0:
            return 1
        # recursively calculate half = a^(b//2) instead of calculating a^b directly, divide the exponent by 2 at every recursive call
        half = self.power(a, b // 2)
        # square the previously calculated half result if b is even: a^b = a^(b//2) * a^(b//2) therefore: result = half * half apply modulo M to keep the result manageable.
        result = (half * half) % self.M
        # if the exponent is odd, one additional factor of a is required if b is odd: a^b = a^(b//2) * a^(b//2) * a  therefore, multiply the squared result by a.
        if b % 2 == 1:
            result = (result * a) % self.M
        # return a^b modulo M.
        return result
    # process XOR after queries 
    def xorAfterQueries(self, nums: list[int], queries: list[list[int]]) -> int:
        # get the total number of elements in nums.
        n = len(nums)
        # calculate the square root decomposition block size ceil(sqrt(n)) divides query step sizes into two categories: 1. small k : k < blockSize & 2. large k: k >= blockSize so, small k queries may affect many indices group and process them together large k queries affect relatively few indices,so process them directly.
        blockSize = math.ceil(math.sqrt(n))
        # dictionary used to group queries having the same small step size K smallkmap[k] stores all queries whose step size is equal to k grouping queries by k allows us to process all queries having the same step size together.
        smallkmap = {}
        # separate small k and large k queries traverse every query each query contains four values:
        # 1. query[0] = L -> starting index
        # 2. query[1] = R -> ending boundary
        # 3. query[2] = K -> step size
        # 4. query[3] = V -> multiplication value
        # query affects the indices: L, L + K, L + 2*K, ...
        # continue while the index is <= R.
        for query in queries:
            # extract the starting index.
            L = query[0]
            # extract the ending boundary.
            R = query[1]
            # extract the step size.
            K = query[2]
            # extract the multiplication value.
            V = query[3]
            # large step size check whether the current query has a large step size.
            if K >= blockSize:
                # when K is large, relatively few indices are affected by this query therefore, directly update every affected index instead of storing the query range(L, R + 1, K) generates: L, L + K, L + 2*K, ... the ending boundary R is included whenever an affected index reaches it.
                for i in range(L, R + 1, K):
                    # multiply the current element by V apply modulo M to prevent the multiplication result from becoming too large.
                    nums[i] = (nums[i] * V) % self.M
            # small step size 
            else:
                # when k is small, a query may affect many elements processing every affected index directly for every query could be expensive instead, store this query so that all queries having the same K can be processed together using a multiplicative difference array check whether this step size K already exists in our dictionary if it does not exist, create an empty list to store queries having this step size.
                if K not in smallkmap:
                    smallkmap[K] = []
                # add the current query to the list corresponding to its step size K.
                smallkmap[K].append(query)
        # process each small k groups distinct small step size separately k represents the current step size allQueries contains every query having this particular step size K.
        for K, allQueries in smallkmap.items():
            # create a multiplicative difference array initially, every position contains 1 use 1 instead of 0 because 1 is the multiplicative identity: x * 1 = x this difference array stores multiplication updates rather than addition updates unlike an ordinary difference array use modular multiplication and modular multiplicative inverses.
            diff = [1] * n
            # apply all queries having the same k process every query belonging to the current step-size group.
            for query in allQueries:
                # extract the starting index.
                L = query[0]
                # extract the ending boundary.
                R = query[1]
                # extract the multiplication value.
                V = query[3]
                # mark the beginning of the update the current query affects the indices: L, L + K, L + 2*K, ... starting from index L, these elements must be multiplied by v therefore, multiply the difference-array value at index L by v this marks the beginning of the multiplication effect.
                diff[L] = (diff[L] * V) % self.M
                # find the first index after the update range  calculate the number of complete K-sized jumps possible from L without exceeding R.
                steps = (R - L) // K
                # calculate the first index immediately after the last affected index formula: next_index = L + (steps + 1) * K 
                next_index = L + (steps + 1) * K
                # cancel the multiplication effect check whether next_index is inside nums if it is inside the array, must cancel the multiplication effect starting there if it is outside the array, there are no remaining indices that need this cancellation.
                if next_index < n:
                    # calculate the modular multiplicative inverse of v since M is prime and V is not divisible by M Fermat's Little Theorem gives: inverse(V) = V^(M - 2) % M
                    inverse = self.power(V, self.M - 2)
                    # multiply the difference-array value at next_index by the modular inverse this cancels the multiplication by V that started at index L consequently, the query contributes multiplication by V only to the affected indices in the sequence: L, L + K, L + 2*K, ...
                    diff[next_index] = (diff[next_index] * inverse) % self.M
            # calculate cummulative product reconstruct the multiplication effect for every index in the current K group to calculate the cumulative multiplication effect at index i, combine its difference value with the accumulated effect at index i - K use i - K instead of i - 1 because the affected indices are separated by K.
            for i in range(n):
                # check whether an index exists K positions before the current index.
                if i - K >= 0:
                    # multiply the current difference value by the cumulative multiplication effect from the previous index in the same remainder-based sequence after this operation, diff[i] contains the combined multiplication factor affecting index i from all queries in the current K group apply modulo M to keep the result within the required range.
                    diff[i] = (diff[i] * diff[i - K]) % self.M
            # apply cummulative effects to nums traverse every element in nums.
            for i in range(n):
                # multiply the current element by the cumulative multiplication factor calculated for this index diff[i] represents the combined effect of all queries having the current K multiplying nums[i] by diff[i] applies all those query updates together since different K groups are processed separately apply each group multiplication effects to nums.
                nums[i] = (nums[i] * diff[i]) % self.M
        # calculate the final XOR initialize the final XOR result to zero XOR with zero does not change a number a ^ 0 = a
        result = 0
        # traverse every element in the updated nums array.
        for num in nums:
            # XOR the current updated number with the accumulated result.
            # 1. XOR properties:  a ^ 0 = a & a ^ a = 0
            # this combines all updated elements into one final XOR value.
            result ^= num
        # return the XOR of all elements after processing every query.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)