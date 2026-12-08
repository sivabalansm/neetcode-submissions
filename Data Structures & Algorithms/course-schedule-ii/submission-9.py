class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indeg = [0] * numCourses
        adj = defaultdict(list)
        for crs, pre in prerequisites:
            adj[pre].append(crs)
            indeg[crs] += 1
        
        q = deque([crs for crs in range(numCourses) if indeg[crs] == 0])
        res = []
        taken = 0
        while q:
            n = q.popleft()
            res.append(n)
            taken += 1
            for nei in adj[n]:
                indeg[nei] -= 1
                if indeg[nei] == 0:
                    q.append(nei)
        return res if taken == numCourses else []

