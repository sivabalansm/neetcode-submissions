from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indeg = [0] * numCourses
        adj = defaultdict(list)

        for crs, pre in prerequisites:
            adj[pre].append(crs)
            indeg[crs] += 1
        
        q = deque([i for i in range(numCourses) if indeg[i] == 0])

        count = 0
        while q:
            n = q.popleft()
            count += 1
            for crs in adj[n]:
                indeg[crs] -= 1
                if indeg[crs] == 0:
                    q.append(crs)
        return count == numCourses
        