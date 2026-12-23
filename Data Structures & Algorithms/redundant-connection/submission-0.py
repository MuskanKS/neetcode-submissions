class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        parent = [i for i in range(n + 1)]
        rank = [0] * (n + 1)

        for u, v in edges:
            if not self.union(u, v, parent, rank):
                return [u, v]

    def union(self, u, v, parent, rank):
        pu = self.find(u, parent)
        pv = self.find(v, parent)

        if pu == pv:
            return False
        
        if rank[pu] < rank[pv]:
            parent[pu] = pv
        elif rank[pu] > rank[pv]:
            parent[pv] = pu
        else:
            parent[pu] = pv
            rank[pv] += 1
        return True

    def find(self, x, parent):
        if parent[x] != x:
            parent[x] = self.find(parent[x], parent)
        return parent[x]