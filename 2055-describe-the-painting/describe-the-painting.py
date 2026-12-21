# Brute Force Code & Optimal Code
class Solution:
    def splitPainting(self, segments: list[int]):
        # creater the evernts dictionary events[position] stores the total changes in the colors sum at this position
        # 1. at the start of a segment add its colour
        # 2. at the end of segment subtract its colour
        # this is similar to diffrence array but use dictionary becayse the coordinates can be large
        events = {}
        # traverse every painting segment
        for segment in segments:
            # each segment contains [start, end, color]
            start = segment[0]
            end = segment[1]
            color = segment[2]
            # add the color at the starting position if another segement also start or ends heere acuumulate the changes instend of overalapping it 
            events[start] = events.get(start, 0) + color
            # subtract the color at the ending position a segment [start, end, color] cover the half open interval [start, end] threfore its color stops contributing at end
            events[end] = events.get(end, 0) - color
        # sort all unique events position
        positions = sorted(events)
        # store the final painted intervals
        result = []
        # if there are no segement there is nothing to paint
        if not positions:
            return result
        # intialize the sweep line the first events position becomes the starting position of the first possible output interval 
        start = positions[0]
        # currentsum stores the sum of all active colors apply the events at the first position before processing the inversal to its right
        currrentsum = events[start]
        # process consecutive events positions start from index 1 because the envents at index 0 has already been processed
        i = 1
        while i < len(positions):
            # current events positions this is also the end of the interval that are about to process
            end = positions[i]
            # between start and end no segement starts or ends so the color sum remains contant if currentsum is positive this inversal contains at least one active painiting segment
            if currrentsum > 0:
                # store the interval as [start, end, sum of active colors]
                result.append([start, end, currrentsum])
            # move the staring position to the current events position for the next intervals
            start = end
            # apply all color changes at this position 
            # 1. positive values represnt segments starting
            # 2. negative values represnt segements ending
            # the updated sum applies to the intervals immediately to the right of this position
            currrentsum += events[end]
            # move to the next events position
            i += 1
        # no interval exists after the final events position
        return result 

# Time Complexity : O(N)
# Space Complexity : O(N)