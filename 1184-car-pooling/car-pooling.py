# Brute Force Code & Optimal Code
class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        # create the diffrence array of size 1001 diffrence[i] represents the change in the number of passengers at location i initially, all locations have a passenger change of 0.
        diffrence = [0] * 1001
        # apply the diffrence aarray technique traverse every trip each trip contains three values:
        # 1. trip[0] = number of passengers
        # 2. trip[1] = pickup location
        # 3. trip[2] = drop-off location
        # trip [count, start, end] means:
        # 1. passengers get into the car at 'start'.
        # 2. passengers get out of the car at 'end'.
        # therefore, the passenger count changes over the interval [start, end).
        for trip in trips:
            # extract the number of passengers in this trip.
            count = trip[0]
            # extract the pickup location.
            start = trip[1]
            # extract the drop-off location.
            end = trip[2]
            # increase the passenger count at the pickup location these passengers become active starting from this location.
            diffrence[start] += count
            # decrease the passenger count at the drop-off location these passengers leave the car at this location so they are no longer counted from this point onward.
            diffrence[end] -= count
        # intitialize the prefix sum store the current number of passengers in the car initially, the car has no passengers.
        cumSum = 0
        # calculate passenger count using prefix sum traverse every location from 0 through 1000 by accumulating the difference array calculate the actual number of passengers in the car at each location.
        for i in range(1001):
            # apply the passenger count change at location i this gives the total number of passengers currently inside the car.
            cumSum += diffrence[i]
            # check the car capacity  if the current passenger count exceeds the available car capacity, the trips cannot be completed successfully.
            if cumSum > capacity:
                # at least one location requires more seats than the car has available.
                return False
        # return the result if the passenger count never exceeded capacity at any location, all trips can be completed.
        return True

# Time Complexity : O(N)
# Space Complexity : O(N)