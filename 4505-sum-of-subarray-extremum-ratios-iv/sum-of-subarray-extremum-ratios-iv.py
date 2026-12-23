
class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        n = len(nums)
        limit = max(nums)

        previous_smaller = [-1] * n
        next_smaller = [n] * n

        stack = []

        for index, value in enumerate(nums):
            while stack and nums[stack[-1]] > value:
                next_smaller[stack.pop()] = index

            if stack:
                previous_smaller[index] = stack[-1]

            stack.append(index)

        position = [-1] * (limit + 1)

        for index, value in enumerate(nums):
            position[value] = index

        queries = [[] for _ in range(limit + 1)]

        for index, value in enumerate(nums):
            for threshold in range(value * 2, limit + 1, value):
                queries[threshold].append(index)

        left_parent = list(range(n + 1))
        right_parent = list(range(n + 1))

        below_count = [0] * n

        for threshold in range(2, limit + 1):

            removed = position[threshold - 1]

            if removed != -1:

                p = removed

                while left_parent[p] != p:
                    left_parent[p] = left_parent[left_parent[p]]
                    p = left_parent[p]

                left_parent[removed + 1] = p

                p = removed + 1

                while right_parent[p] != p:
                    right_parent[p] = right_parent[right_parent[p]]
                    p = right_parent[p]

                right_parent[removed] = p

            for index in queries[threshold]:

                p = index

                while left_parent[p] != p:
                    left_parent[p] = left_parent[left_parent[p]]
                    p = left_parent[p]

                previous_blocker = p - 1

                p = index + 1

                while right_parent[p] != p:
                    right_parent[p] = right_parent[right_parent[p]]
                    p = right_parent[p]

                next_blocker = p

                left_boundary = previous_smaller[index]

                if previous_blocker > left_boundary:
                    left_boundary = previous_blocker

                left_choices = index - left_boundary

                right_boundary = next_smaller[index]

                if next_blocker < right_boundary:
                    right_boundary = next_blocker

                right_choices = right_boundary - index

                below_count[index] += left_choices * right_choices

        answer = 0

        for index, value in enumerate(nums):

            total_subarrays = (
                (index - previous_smaller[index])
                * (next_smaller[index] - index)
            )

            maximum_ratio = limit // value

            answer += (
                maximum_ratio * total_subarrays
                - below_count[index]
            )

        return answer
