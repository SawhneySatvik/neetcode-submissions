from collections import defaultdict

class TimeMap:
    def __init__(self):
        self.hash_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hash_map[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if not self.hash_map[key]:
            return ""
        record = self.hash_map[key]

        l, h = 0, len(record) - 1

        while l <= h:
            m = (l+h) // 2
            time = record[m][1]

            if time == timestamp:
                return record[m][0]
            
            elif timestamp < time:
                h = m - 1
            
            else:
                l = m + 1
        
        return record[h][0] if h >= 0 else ""