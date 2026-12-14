# Brute Force Code & Optimal Code
class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int):
        # intialize the two pointer 
        # 1. i represents the starting index of the current window
        # 2. j represents the ending index of the current window
        i = 0
        j = 0
        # store the maximum sum found amoung all valid subarray of exactly k element intialize it to 0 because the problem contains positive intergers
        result = 0
        # store the sum of all element currently present inside the sliding window instend of recaculting the sum every time update it when element enter of leaves the window
        currentwindowsum = 0
        # store all element currently present in the window set allow us to check wheather an element already exists in the current window this help us maintain window containing only distinct element
        st = set()
        # traverse the array using the right pointer
        while j < len(nums):
            # remove duplicates from the window check wheater the current element nums[j] is already present in the window if it exists adding it would create duplicate therefore shrink the window from the left until nums[j] is no longer present in the set
            while nums[j] in st:
                # remove the leftmost element from the current window sum because it is leaving
                currentwindowsum -= nums[i]
                # remove the leftmost element from the set this updates the set of represent the element remaining inside the window
                st.remove(nums[i])
                # move the left pointer one position forward
                i += 1
            # include the current element add the current element to window sum
            currentwindowsum += nums[j]
            # insert the current element into set at this points nums[j] was not already present so the current window contains distinct element
            st.add(nums[j])
            # check wheater window size is k calculate the currrent window size j - i + 1 if its size is exactly k have valid candidate subarray containing k distinct element
            if j - i + 1 == k:
                # update the maximum sum using the current window sum since all element are distinct and window contains exactly k element this window is valid
                result = max(result, currentwindowsum)
                # shrink the window remove the leftmost element form the window sum do this because the next window must start at the next position 
                currentwindowsum -= nums[i]
                # remove the outgoing element from the set this keep the set synchronized with the element remaining in the window 
                st.remove(nums[i])
                # move the left pointer forward
                i += 1
            # move thr right pointer forward to process the next element of the array
            j += 1
        # return the maximum sum amoung all valid subarray of exactly k distinct element if no valid subarray exists retult remain 0
        return result 


# Time Complexity : O(N)
# Space Complexity : O(N)   