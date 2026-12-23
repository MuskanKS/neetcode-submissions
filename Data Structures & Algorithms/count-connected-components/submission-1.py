class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        hs = set()

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        count = 0

        for i in range(n):
            if i not in hs:
                self.helper(hs, i, adj)
                count += 1
        return count


    def helper(self, hs, i, adj):
        q = deque()
        q.append(i)
        hs.add(i)

        while q:
            curr = q.popleft()
            for neigh in adj[curr]:
                if neigh not in hs:
                    q.append(neigh)
                    hs.add(neigh)