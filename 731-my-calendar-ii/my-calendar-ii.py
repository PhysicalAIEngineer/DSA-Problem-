# Brute Force Code & Optimal Code
class MyCalendarTwo:
    def __init__(self):
        # create a dictionary to store booking events.
        # 1. key   = time at which an event occurs.
        # 2. value = change in the number of active bookings.
        # every booking [startTime, endTime) generates two events:
        # 1. +1 at startTime: new booking becomes active.
        # 2. -1 at endTime: booking stops being active.
        # use a dictionary instead of a normal difference array because the event times can be large.
        self.events = {}
    def book(self, startTime: int, endTime: int) -> bool:
        # add the new booking to the evernts increase the event count at startTime by 1 this represents the beginning of the new booking get(startTime, 0) returns the existing event value if startTime is already present in the dictionary otherwise, it returns 0 then add 1 because one additional booking starts here.
        self.events[startTime] = self.events.get(startTime, 0) + 1
        # decrease the event count at endTime by 1 this represents the ending of the new booking at endTime, this booking is no longer active together, these two updates represent the half-open interval [startTime, endTime).
        self.events[endTime] = self.events.get(endTime, 0) - 1
        # intialize the active booking counter  store the number of bookings currently active during the sweep line traversal initially, no bookings are active before processing the first event.
        count = 0
        # apply the sweep line technique process all event times in ascending order sorting ensures that booking starts and ends are processed in chronological order this allows us to reconstruct the number of active bookings at every point in time.
        for time in sorted(self.events):
            # apply the event change at the current time.
            # 1. positive value means bookings are starting.
            # 2. negative value means bookings are ending.
            # resulting count represents the number of active bookings immediately after applying all changes at this timestamp.
            count += self.events[time]
            # check wheater triple booking occurs  MyCalendarTwo allows at most two simultaneous
            # bookings if the active booking count becomes greater than 2 at least three bookings overlap therefore, the newly added booking must be rejected.
            if count > 2:
                # rollback the invalid booking  undo the starting event of the newly added booking.previously increased the event count at startTime by 1 subtract 1 to restore its original value.
                self.events[startTime] -= 1
                # undo the ending event of the newly added booking previously decreased the event count at endTime by 1 add 1 to restore its original value.
                self.events[endTime] += 1
                # return False because this booking would cause three or more simultaneous bookings rollback ensures that the calendar remains unchanged by the rejected booking.
                return False
        # accept the valid booking if the entire sweep line traversal completes without finding an active booking count greater than 2 the new booking is valid keep the updated event dictionary because the booking has been successfully accepted.
        return True

# Time Complexity : O(N)
# Space Complexity : O(N)