class MedianFinder:

    def __init__(self):
        self.maxHeap = []
        self.minHeap = []
        self.count = 0  

    def addNum(self, num: int) -> None:
        self.count += 1
        if (not self.maxHeap):
            heapq.heappush(self.maxHeap, -num)
        elif(not self.minHeap):
            if (-num < self.maxHeap[0]):
                heapq.heappush(self.minHeap, num)
            else:
                temp = heapq.heappop(self.maxHeap)
                heapq.heappush(self.maxHeap, -num)
                heapq.heappush(self.minHeap, -temp)
        elif (self.count % 2 != 0):
            if (num > self.minHeap[0]):
                temp = heapq.heappop(self.minHeap)
                heapq.heappush(self.maxHeap, -temp)
                heapq.heappush(self.minHeap, num)
            else:
                heapq.heappush(self.maxHeap, -num)
        else:
            if (-num > self.maxHeap[0]):
                temp = -heapq.heappop(self.maxHeap)
                heapq.heappush(self.minHeap, temp)
                heapq.heappush(self.maxHeap, -num)
            else:
                heapq.heappush(self.minHeap, num)
    def findMedian(self) -> float:
        if (self.count % 2 == 0):
            return float((-self.maxHeap[0] + self.minHeap[0])) / 2
        else:
            return float(-self.maxHeap[0])
        