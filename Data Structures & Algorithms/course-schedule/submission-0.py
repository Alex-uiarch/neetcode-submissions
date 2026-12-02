class Solution:
    def dfs(self, states: List[int], course: int, graph):
        if states[course] == 1:
            return True
        if states[course] == 2:
            return False
        states[course] = 1

        for x in graph[course]:
            if self.dfs(states, x, graph) == True:
                return True

        states[course] = 2

        return False
    
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        states = [0] * numCourses
        graph =  {i: [] for i in range(numCourses)}   

        for course, prereq in prerequisites:
            graph[prereq].append(course)

        for course in graph:
            if states[course] == 0:
                if self.dfs(states, course, graph) == True:
                    return False

        return True