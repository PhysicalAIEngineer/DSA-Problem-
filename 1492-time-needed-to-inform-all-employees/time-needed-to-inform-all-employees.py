# Brute Force Code & Optimal Code
class Solution:
    def __init__(self):
        # store the maximum time required to inform any employee in the entire organization
        self.maxTime = 0
    def DFS(self, adj, informtime, current_employee, current_time):
        # update maximum times : update the maximum time using the current employee total information receiving time current_time represents the total time elapsed from the moment the head starts informing the organization until the current employee receives the information keep track of the maximum because the employee who receives the information last determines the total time needed for the entire organization
        self.maxTime = max(self.maxTime, current_time)
        # visit all subordinates : traverse all employees directly managed by the current employess so adj[current_employee] contains the IDs of all direct subordinates of the current employee
        for visit in adj[current_employee]:
            # recusively visit the current subordindates recerives the information only after current employee has spent informtime[current_time] minutes informing their subordinates therefore add the current employee infroming time to the accumulated time
            self.DFS(adj, informtime, visit, current_time + informtime[current_employee])
    def numOfMinutes(self, n, headid, manager, informtime):
        # bulid the adjacency list : create an adjaceny list to represent the organization hirearchy as tree adj[manager] contain all employees directly managed by the manager
        adj = [[] for _ in range(n)]
        # traverse every employee in the organization the index i represents the employee id
        for child in range(n):
            # get the id of the current employee manager
            manager_i = manager[child]
            # if manager_i is -1 this employee is the head of the organization and does not have manager therefore not  add head to anyone 
            if manager_i != -1:
                adj[manager_i].append(child)
        # start DFS reset the maximum time before starting DFS the head of the organization starts informing employees at time 0
        self.maxTime = 0
        # start DFS from the head of the organization intial parameters:
        # 1. headid : employee who manages the entire organization
        # 2. current_time = 0 : no time has elaped yet
        self.DFS(adj, informtime, headid, 0)
        # return the maximum time required to inform every employee in the organization
        return self.maxTime

# Time Complexity : O(N)
# Space Complexity : O(N)
