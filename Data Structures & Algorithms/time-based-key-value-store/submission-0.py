class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        records = self.store[key]

        l, r = 0, len(records)-1
        result = ""

        while l <= r:
            mid = (l+r)//2
            time, value = records[mid]
            if time == timestamp:
                return value
            elif time > timestamp:
                r = mid - 1
            else:
                # time < timestamps
                result = value
                l = mid + 1
        return result
        # we know key is there
        # we 
        
"""
A dict with a (key, timestamps): va
it should work it will be a tuple a key
"""