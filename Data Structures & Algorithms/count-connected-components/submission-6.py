from collections import defaultdict
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        sn = set()
        def dfs(no):
            if no in sn:
                return
            sn.add(no)
            for nei in adj[no]:
                dfs(nei)
        
        res = 0
        for no in range(n):
            if no not in sn:
                dfs(no)
                res += 1
        return res
