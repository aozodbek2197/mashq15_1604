# 1-mashq
class Config:
    def __init__(self):
        self.settings = {"debug": True}

    def get(self, key):
        return self.settings.get(key)
# 2-mashq
class Logger:
    def log(self, msg, level="INFO"):
        print(f"[{level}] {msg}")
# 3-mashq
class Paginator:
    def __init__(self, data, size):
        self.data = data
        self.size = size

    def get_page(self, page):
        start = (page-1)*self.size
        return self.data[start:start+self.size]
# 4-mashq
import time

class Cache:
    def __init__(self):
        self.data = {}

    def set(self, key, value, ttl):
        self.data[key] = (value, time.time()+ttl)

    def get(self, key):
        val = self.data.get(key)
        if not val:
            return None
        value, exp = val
        if time.time() > exp:
            return None
        return value
# 5-mashq
class Queue:
    def __init__(self):
        self.q = []

    def push(self, item):
        self.q.append(item)

    def pop(self):
        return self.q.pop(0)
