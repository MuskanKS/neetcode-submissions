class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n-1:
            return False

        adj = [[] for i in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        q = deque()
        q.append(0)
        hs = set()
        hs.add(0)

        while q:
            curr = q.popleft()
            for neigh in adj[curr]:
                if neigh not in hs:
                    q.append(neigh)
                    hs.add(neigh)

        return len(hs) == n