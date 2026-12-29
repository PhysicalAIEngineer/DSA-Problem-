# Brute Force Code & Optimal Code
class Solution:
    def getDescentPeriods(self, prices: List[int]) -> int:
        # initially, count the first single-day period every individual day is a valid smooth descent period.
        result = 1
        # count represents the number of valid smooth descent periods ending at the current day initially, the first day forms one valid period.
        count = 1
        # start from the second day because we need to compare the current day's price with the previous day's price.
        for i in range(1, len(prices)):
            # check whether the current price is exactly one less than the previous day's price if true, the current day continues the consecutive smooth descent sequence.
            if prices[i - 1] - prices[i] == 1:
                # extend the existing descent sequence every valid descent period ending at the previous day can now be extended by the current day also, the current day itself forms one additional single-day period.
                count += 1
            else:
                # consecutive descent sequence is broken the current day can only form a single-day smooth descent period therefore, reset count to 1.
                count = 1
            # add the number of valid smooth descent periods ending at the current day to the overall answer.
            result += count
        # return the total number of smooth descent periods.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)