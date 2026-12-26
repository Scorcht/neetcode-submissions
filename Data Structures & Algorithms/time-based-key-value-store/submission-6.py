class TimeMap:

    def __init__(self):
        self.regMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if (key in self.regMap):
            self.regMap[key].append((value, timestamp))
        else:
            self.regMap[key] = [(value, timestamp)]

    def get(self, key: str, timestamp: int) -> str:
        if (not key in self.regMap):
            return ""
        arr = self.regMap[key]
        left = 0
        right = len(arr) - 1
        best = arr[0]
        while (left <= right):
            mid = (left + right) // 2
            if (timestamp < arr[mid][1]):
                right = mid - 1
            elif (timestamp > arr[mid][1]):
                left = mid + 1
                if (arr[mid][1] > best[1]):
                    best = arr[mid]
            else:
                return arr[mid][0]
        if (timestamp < best[1]):
            return ""
        return best[0]


