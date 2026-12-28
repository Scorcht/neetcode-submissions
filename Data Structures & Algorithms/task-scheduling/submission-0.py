class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        hasher = {}
        for i in range(len(tasks)):
            if not tasks[i] in hasher:
                hasher[tasks[i]] = 1
            else:
                hasher[tasks[i]] += 1
        maxHeap = [-n for n in hasher.values()]
        heapq.heapify(maxHeap)

        time = 0
        cooldown = deque()
        while maxHeap or cooldown:
            time += 1

            if not maxHeap:
                time = cooldown[0][1]
            else:
                count = 1 + heapq.heappop(maxHeap)
                if count:
                    cooldown.append([count, time + n])
            if cooldown and cooldown[0][1] == time:
                heapq.heappush(maxHeap, cooldown.popleft()[0])
        return time