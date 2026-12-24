class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {}
        indegree = {}

        for word in words:
            for ch in word:
                adj[ch] = set()
                indegree[ch] = 0

        for i in range(len(words) - 1):
            w1 = words[i]
            w2 = words[i + 1]
            
            length = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1.startswith(w2):
                return ""

            for j in range(length):
                if w1[j] != w2[j]:
                    u = w1[j]
                    v = w2[j]
                    if v not in adj[u]:
                        adj[u].add(v)
                        indegree[v] += 1
                    break
        
        q = deque()

        for ch in indegree:
            if indegree[ch] == 0:
                q.append((ch))

        res = []

        while q:
            curr = q.popleft()
            res.append(curr)
            for neigh in adj[curr]:
                indegree[neigh] -= 1
                if indegree[neigh] == 0:
                    q.append((neigh))

        
        return "".join(res) if len(res) == len(indegree) else ""
