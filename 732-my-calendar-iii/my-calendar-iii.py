# Brute Force Code & Optimal Code
class MyCalendarThree:
    def __init__(self):
        # create the event dictionary store the change in the number of active bookings at each event time 
        # 1. key = event time
        # 2. value = change in the active booking count
        # for booking [starttime, endtime]:
        # 1. +1 at starttime : booking begins
        # 2. -1 at starttime : booking ends
        # multiple events at the same time combined into single net changes
        self.events = {}
    def book(self, starttime: int, endtime: int):
        # add the new booking increase the active booking count by 1 starting from starttime if starttime is not already in the dictionary get() return 0
        self.events[starttime] = self.events.get(starttime, 0) + 1
        # decrease the active booking count by 1 starting from endtime the interval is half open [starttime, endtime] so the booking is no longer active at endtime
        self.events[endtime] = self.events.get(endtime, 0) - 1
        # intialize the sweep line variables
        # number of active bookings at the current event time
        count = 0
        # maximum number of overlapping bookings found at any time amoung all bookings so far
        maximumnumber = 0
        # sweep through event times in sorted orders sort the events times so that process them from earliest to latest 
        for time in sorted(self.events):
            # apply the net changes at the current time positive change means more bookings start than end at this time negative change means more bookings end than start at this times
            count += self.events[time]
            # update the maximum number of simultaneous bookings encounted during he sweep
            maximumnumber =  max(maximumnumber, count)
        # return the maximum overlap after addind the new bokkings
        return maximumnumber 

# Time Complexity : O(N)
# Space Complexity : O(N)
