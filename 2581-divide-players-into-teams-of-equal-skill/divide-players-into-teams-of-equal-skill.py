# Brute Force Code & Optimal Code
class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        # calculate the sum of the skills of all players.
        total = sum(skill)
        # divide all players into teams of exactly 2 players therefore, the number of teams will be len(skill) // 2 every team must have the same total skill so, the required skill sum of each team is:
        # target = total / number_of_teams
        #        = total / (len(skill) // 2)
        #        = (2 * total) / len(skill)
        # if (2 * total) is not divisible by len(skill) an equal team skill sum is impossible.
        if (2 * total) % len(skill):
            return -1
        # create a frequency counter count[x] represents how many unused players have skill x.
        count = Counter(skill)
        # calculate the required total skill of every team.
        target = (2 * total) // len(skill)
        # stores the sum of chemistry values of all teams chemistry of a team = skill of player 1 * skill of player 2.
        result = 0
        # iterate through the skill values of all players.
        for s in skill:
            # if count[s] is 0, this player has already been paired with another player in an earlier iteration therefore, skip this player.
            if not count[s]:
                continue
            # mark the current player as used decrease the frequency of their skill by 1.
            count[s] -= 1
            # every team must have a total skill equal to target.
            # 1. current player's skill = s
            # 2. required partner's skill = target - s
            difference = target - s
            # check whether an unused player with the required partner skill exists if count[difference] is 0, no suitable partner remains hence, it is impossible to form all teams correctly.
            if not count[difference]:
                return -1
            # calculate the chemistry of the current team and add it to the total chemistry.
            result += s * difference
            # mark the partner as used decrease the frequency of their skill by 1.
            count[difference] -= 1
        # all players have been successfully paired return the total chemistry of all teams.
        return result

# Time Complexity : O(N)
# Space Complexity : O(N)