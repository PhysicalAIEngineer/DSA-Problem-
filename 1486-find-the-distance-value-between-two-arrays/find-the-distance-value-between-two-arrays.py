# Brute Force Code & Optimal Code
class Solution:
    def findTheDistanceValue(self, arr1: List[int], arr2: List[int], d: int) -> int:
        # sort arr2 in ascending order sorting allows us to use binary search (bisect_left).
        arr2.sort()
        # store the number of elements in arr2.
        n = len(arr2)
        # count the number of elements in arr1 whose distance from every element in arr2 is greater than d.
        count = 0
        # traverse every element in arr1.
        for i in range(len(arr1)):
            # find the first index j in arr2 where: arr2[j] >= arr1[i] bisect_left performs binary search and returns the insertion position of arr1[i].
            j = bisect_left(arr2, arr1[i])
            # case 1: j == 0 means every element in arr2 is greater than or equal to arr1[i].
            if j == 0:
                # closest element is arr2[0] count arr1[i] only if their distance is greater than d.
                count += (arr2[0] - arr1[i]) > d
            # case 2: j >= n means every element in arr2 is smaller than arr1[i].
            elif j >= n:
                # closest element is the last element of arr2 count arr1[i] only if their distance is greater than d.
                count += (arr1[i] - arr2[n - 1]) > d
            # case 3: j is somewhere between 0 and n-1 therefore, there are elements on both sides of arr1[i].
            else:
                # 1. arr2[j] is the first element greater than or equal to arr1[i].
                # 2. arr2[j - 1] is the closest element smaller than arr1[i].
                # both distances must be greater than d.
                if (arr2[j] - arr1[i] > d) and (arr1[i] - arr2[j - 1] > d):
                    # both neighboring elements are sufficiently far away.
                    count += 1
        # return the total number of valid elements from arr1.
        return count

# Time Complexity : O(N)
# Space Complexity : O(N)