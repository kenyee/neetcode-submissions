class TimeMap:

    def __init__(self):
        self.store = defaultdict(list) # key to values...values are in ts order

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        left = 0
        values = self.store[key]
        right = len(values)-1
        closest = ""
        while left <= right:
            idx = (left+right)//2
            if values[idx][0] <= timestamp:
                left = idx+1
                closest = values[idx][1]
            else:
                right = idx-1
        return closest            
