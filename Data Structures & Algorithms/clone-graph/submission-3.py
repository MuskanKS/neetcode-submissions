"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        hm = {}
        q = deque()
        hm[node] = Node(node.val)
        q.append(node)

        while q:
            curr = q.popleft()
            for neigh in curr.neighbors:
                if neigh not in hm:
                    hm[neigh] = Node(neigh.val)
                    q.append(neigh)
                hm[curr].neighbors.append(hm[neigh])
        return hm[node]