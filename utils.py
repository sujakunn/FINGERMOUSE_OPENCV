import math
from collections import deque

class Smoother:
    def __init__(self, size=5):
        self.buffer = deque(maxlen=size)

    def smooth(self, value):
        self.buffer.append(value)
        return int(sum(self.buffer) / len(self.buffer))


def distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])
