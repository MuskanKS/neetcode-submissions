class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for i in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        hs = set()
        count = 0

        for i in range(n):
            if i not in hs:
                self.helper(i, adj, hs)
                count += 1

        return count

    def helper(self, i, adj, hs):
        q = deque()
        q.append(i)
        hs.add(i)

        while q:
            curr = q.popleft()
            for neigh in adj[curr]:
                if neigh not in hs:
                    hs.add(neigh)
                    q.append(neigh)
