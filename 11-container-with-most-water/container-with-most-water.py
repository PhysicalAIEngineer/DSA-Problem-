# Brute Force Code & Optimal Code
class Solution:
    def maxArea(self, height):
        #  total number of vertical lines.
        n = len(height)
        # snitialize two pointers:
        # i starts at the leftmost line.
        # j starts at the rightmost line.
        i = 0
        j = n - 1
        # stores the maximum water container area found so far.
        water = 0
        # continue while the two pointers have not crossed.
        while i < j:
            # amount of water that can be stored depends on the shorter of the two boundary lines therefore, the effective height is the minimum of height[i] and height[j].
            h = min(height[i], height[j])
            # calculate the width between the two boundary lines the width is the difference between their indices.
            w = j - i
            # calculate the area of water that can be stored between the current two lines Area = Height * Width
            area = h * w
            # update the maximum area if the current container can hold more water than the previous best container.
            water = max(water, area)
            # move the left pointer towards the right skip all lines whose heights are less than or equal to the current limiting height these lines cannot produce a larger area with the current right boundary because the width will decrease and the effective height cannot increase.
            while i < j and height[i] <= h:
                i += 1
            # move the right pointer towards the left similarly, skip all lines whose heights are less than or equal to the current limiting height this helps us search for a potentially taller boundary.
            while i < j and height[j] <= h:
                j -= 1
        # return the maximum water container area found.
        return water

# Time Complexity : O(N)
# Space Complexity : O(N)