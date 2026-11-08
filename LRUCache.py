class LRUCache(object):

    def __init__(self, capacity):
        self.cache = {}
        self.leastRecent = deque()
        self.capacity = capacity

        

    def get(self, key):
        """
        :type key: int
        :rtype: int
        """
        if key not in self.cache:
            return -1

        if key in self.leastRecent:
            self.leastRecent.remove(key)
        self.leastRecent.append(key)
        return self.cache[key]
        

    def put(self, key, value):
        """
        :type key: int
        :type value: int
        :rtype: None
        """
        if (key not in self.cache) and (len(self.cache) + 1 > self.capacity):
            del self.cache[self.leastRecent.popleft()]

        if key in self.leastRecent:
            self.leastRecent.remove(key)
        self.leastRecent.append(key)
        self.cache[key] = value
        return

        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
