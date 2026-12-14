class TimeMap:

    def __init__(self):
        self.d = dict()

        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.d :
            self.d[key] = [(timestamp, value)]
        else :
            self.d[key].append((timestamp, value))
        
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d or timestamp < self.d[key][0][0] : 
            return("")
        l, r = 0, len(self.d[key])
        while l + 1 < r :
            center = (l + r) // 2
            if self.d[key][center][0] > timestamp :
                r = center 
            elif self.d[key][center][0] < timestamp :
                l = center 
            else : 
                return self.d[key][center][1]
        return self.d[key][l][1]  
        
        
