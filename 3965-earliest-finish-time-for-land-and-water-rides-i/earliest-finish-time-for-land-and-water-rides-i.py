# Brute Force Code & Optimal Code
class Solution:
    # helper function to calculate the earliest finish time when one activity type must be completed before another.
    # 1. start1    = start times of the first activity type
    # 2. duration1 = durations of the first activity type
    # 3. start2    = start times of the second activity type
    # 4. duration2 = durations of the second activity type
    def findFinishTime(self, start1, duration1, start2, duration2):
        # initially, assume the first activity finishes at an infinitely large time update this value to find the earliest possible finish time among all first activities.
        finish1 = float('inf')
        # try every available option for the first activity.
        for i in range(len(start1)):
            # calculate when the current first activity finishes. # 1. finish time = start time + duration
            current_finish = start1[i] + duration1[i]
            # keep the minimum finish time among all options.
            finish1 = min(finish1, current_finish)
        # initially, assume the second activity finishes at an infinitely large time.
        finish2 = float('inf')
        # try every available option for the second activity.
        for i in range(len(start2)):
            # second activity cannot start before:
            # 1. its own available start time: start2[i].
            # 2. the first activity has finished: finish1.
            # therefore, its actual start time is: max(finish1, start2[i]) add its duration to calculate the finish time.
            current_finish = max(finish1, start2[i]) + duration2[i]
            # keep the earliest finish time among all possible second activities.
            finish2 = min(finish2, current_finish)
        # return the earliest time at which both activities have been completed in this order.
        return finish2
    def earliestFinishTime(self, landstartTime, landduration, waterstartTime, waterduration):
        # land activity first then water activity  first complete a land activity. after finishing it, complete a water activity.
        first_water_activity = self.findFinishTime(landstartTime, landduration, waterstartTime, waterduration)
        # first complete a water activity. after finishing it, complete a land activity.
        land_water_activity = self.findFinishTime(waterstartTime,waterduration, landstartTime, landduration)
        # return the minimum finish time from both possible orders.
        return min(first_water_activity, land_water_activity)

# Time Complexity : O(N)
# Space Complexity : O(N)