class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)
        mah = [val for val in freq.values()]
        heapq.heapify_max(mah)
        q = deque()

        time = 0
        while mah or q:
            if not mah:
                time = q[0][0]
            
            while q and time >= q[0][0]:
                _, ta = q.popleft()
                heapq.heappush_max(mah, ta)
            
            ta = heapq.heappop_max(mah)
            ta -= 1
            time += 1
            if ta > 0:
                q.append((time + n, ta))
        return time
