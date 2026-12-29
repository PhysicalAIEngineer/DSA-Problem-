# Brute Force Code & Optimal Code
class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        # sort the greed factors of children in ascending order this puts the least greedy child first.
        g.sort()
        # sort the cookie sizes in ascending order this allows us to try the smallest available cookie first.
        s.sort()
        # total number of children.
        m = len(g)
        # total number of available cookies.
        n = len(s)
        # pointer i tracks the current child initially start with the least greedy child.
        i = 0
        # pointer j tracks the current cookie initially, we start with the smallest cookie.
        j = 0
        # continue while:
        # 1. there are still children to consider.
        # 2. there are still cookies available.
        while i < m and j < n:
            # check whether the current cookie is large enough to satisfy the current child.
            if g[i] <= s[j]:
                # current child is satisfied move to the next child because each child can receive at most one cookie.
                i += 1
            # move to the next cookie if the cookie satisfied the child, it has been used if it was too small, we discard it because it cannot satisfy the current child or any more greedy child.
            j += 1
        # i represents the number of children successfully satisfied.
        return i

# Time Complexity : O(N)
# Space Complexity : O(N)