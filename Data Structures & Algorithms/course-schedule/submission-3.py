class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            adj[b].append(a)
            indegree[a] += 1
        
        q = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                q.append((i))

        completed = 0

        while q:
            curr = q.popleft()
            completed += 1
            for neigh in adj[curr]:
                indegree[neigh] -= 1
                if indegree[neigh] == 0:
                    q.append((neigh))

        return completed == numCourses

