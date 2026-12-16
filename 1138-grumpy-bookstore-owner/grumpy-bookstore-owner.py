# Brute Force Code & Optimal Code
class Solution:
    def maxSatisfied(self, customers, grumpy, minutes):
        # store the total number of customers.
        n = len(customers)
        # store the number of customers who are currently unsatisfied inside the sliding window customer is unsatisfied only when:
        # 1. bookstore owner is grumpy (grumpy[i] == 1).
        # 2. customers arrive at that minute.
        # therefore, customers[i] * grumpy[i] gives the number of unsatisfied customers at index i.
        unsatisfied = 0
        # calculate unsatisfied customenrs in the first window of size minutes 
        for i in range(minutes):
            # count customers who are unsatisfied during the first 'minutes' positions.
            unsatisfied += customers[i] * grumpy[i]
        # initially, assume that the first window gives the maximum number of customers we can save.
        maxunsatisfied = unsatisfied
        # 'i' represents the left boundary of the sliding window.
        i = 0
        # 'j' represents the position immediately after the right boundary of the first window.
        j = minutes
        # move the window until its right boundary reaches the end of the customers array.
        while j < n:
            # add the unsatisfied customers entering the window from the right side.
            unsatisfied += customers[j] * grumpy[j]
            # remove the unsatisfied customers leaving the window from the left side.
            unsatisfied -= customers[i] * grumpy[i]
            # update the maximum number of unsatisfied customers that can be saved by applying the secret technique to this window.
            maxunsatisfied = max(maxunsatisfied, unsatisfied)
            # move both window boundaries one position to the right.
            i += 1
            j += 1
        # count customers who are already satisfied  start with the maximum number of unsatisfied customers that we can make satisfied by using the secret technique.
        totalcustomers = maxunsatisfied
        # customers arriving when the owner is not grumpy are already satisfied (1 - grumpy[i]) gives:
        # 1.  1 when grumpy[i] == 0
        # 2.  0 when grumpy[i] == 1
        # therefore, customers[i] * (1 - grumpy[i]) counts only customers who are already satisfied.
        for i in range(n):
            totalcustomers += customers[i] * (1 - grumpy[i])
        # return the maximum possible number of satisfied customers.
        return totalcustomers

# Time Complexity : O(N)
# Space Complexity : O(N)