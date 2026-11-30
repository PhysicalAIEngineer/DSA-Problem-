# Brute Force Code & Optimal Code 
class Solution:
    def DFS(self, nums: list[int], index: list[int], mp: dict[int, int]):
        # base case : check whether have processed every element in the input array if index reaches len(nums) there are no more elements avaliables to include or exclude thefore the current selection reprents one complete subset
        if index == len(nums):
            # increment the total number of valid subset at this point all selected element satisfy the beaufiul subset condition because checked the condition every time included element
            self.result += 1
            # stop the current recurive call
            return 
        # option 1 do not : include nums[index] in the current subset simply move to the next index hashmp remains unchanged because did not select the current element this explore all possible subset that exclude the current element
        self.DFS(nums, index + 1, mp)
        # option 2: take : check whether nums[index] can be included in the current subset without violating the condition beautifuls subset must not contains two element whose absolte diffrence is exactly k for the current values x the only values that could violate this condition are x - k & x + k this is beause : abs(x - y) == k mp.get(values, 0) return 
        if (mp.get(nums[index] - self.k, 0) == 0 and mp.get(nums[index] + self.k, 0) == 0):
            # choose : include the current element in the subset increase its frequency in the hashmap by one mp stores the frequency of each values currently selected in subset 
            mp[nums[index]] = mp.get(nums[index], 0) + 1
            # explore : recurisvely process the next element with the current element included index + 1 ensures that every inpust position is processed exactly once the updated hashmap is passed to the next call so that future element can check for conflicts
            self.DFS(nums, index + 1, mp)
            # unchoose : after finishing the branch where nums[index] was included restore the hashmap to its previous state decrease the frequency of the current value by 1
            mp[nums[index]] -= 1
            # if the frequency becomes zero this values is no longer included in the current subset remove its key from the hashmap to keep the dicitionary limited to selected values
            if mp[nums[index]] == 0:
                # delecte the current values from the hashmap
                del mp[nums[index]]
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        # intialize the total count of beautiful subset 
        self.result = 0
        # store the given diffrence k as instance variables
        self.k = k
        # create empty hashmap
        mp = {}
        # start DFS from index 0
        self.DFS(nums, 0, mp)
        # DFS also count the empty subset
        return self.result - 1 

# Time Complexity : O(N)
# Space Complexity : O(N)