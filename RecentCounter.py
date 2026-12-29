from collections import deque

class RecentCounter:

    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        # 1. Add the new request timestamp to the back of the queue
        self.q.append(t)
        
        # 2. Remove all timestamps older than [t - 3000] from the front
        while self.q[0] < t - 3000:
            self.q.popleft()
            
        # 3. The remaining elements are all within the valid window
        return len(self.q)
