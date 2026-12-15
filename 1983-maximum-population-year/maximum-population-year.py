# Brute Force Code & Optimal Code
class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:       
        # create the diffrence array  birth and death years are between 1950 and 2050 so that every possible year can be accessed directly using its year as an index diffrence [year] represents the change in population that occurs at the beginning of that year.
        # 1. positive value means people are being added.
        # 2. negative value means people are being removed.
        # initially, every position is zero because no population changes have been recorded.
        diffrence = [0] * 2051
        # apply the diffrence array technique  traverse every person's birth and death information each log contains two values:
        # 1. logs[i][0] = birth year
        # 2. logs[i][1] = death year
        # person is considered alive starting from their birth year, but not during their death year therefore, each person's contribution to the population covers the inclusive range: [birth, death - 1] represent this range efficiently using only two updates in the difference array.
        for log in logs:
            # extract the person's birth year.
            birth = log[0]
            # extract the person's death year.
            death = log[1]
            # increase the population by 1 starting from the person's birth year this person becomes part of the population beginning in this year.
            diffrence[birth] += 1
            # decrease the population by 1 starting from the person's death year this person is not considered alive during the death year negative update cancels the previous population contribution from this year onward.
            diffrence[death] -= 1
        # intitialize variables for the sweep  store the highest population encountered so far initially, the maximum population is zero because no years have been processed yet.
        maxPop = 0
        # store the actual population of the current year this variable is calculated using a running prefix sum of the difference array.
        currPop = 0
        # store the earliest year having the maximum population initialize it to 1950 because the population years in the problem begin at 1950.
        result = 1950
        # calculate population using prefix sum traverse every year from 1950 through 2050. for each year, use the difference array to calculate the actual population during that year.
        for year in range(1950, 2051):
            # add the population change recorded for the current year to the running population this gives the total number of people alive during the current year. in other words: currPop = population of the current year.
            currPop += diffrence[year]
            # check whether the current year population is strictly greater than the maximum population encountered in all previously processed years.
            if currPop > maxPop:
                # update the maximum population because a new highest population has been found.
                maxPop = currPop
                # store the current year as the answer use the strict greater-than operator (>) instead of greater-than-or-equal (>=) this is important because if multiple years have the same maximum population, we want to retain the earliest year.
                result = year
        # return the answer earliest year in which the population reaches its maximum value.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)