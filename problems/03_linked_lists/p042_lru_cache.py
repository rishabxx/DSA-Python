"""
Problem 42: LRU Cache
Difficulty: Medium
Topic: Linked Lists, Design, HashMap
LeetCode: #146

Problem Statement:
    Design a data structure for Least Recently Used (LRU) cache.
    Both get and put must run in O(1) time.

Approach: Doubly Linked List + HashMap
    - HashMap: key → node (O(1) access)
    - DLL: maintains access order (head=LRU, tail=MRU)
    - get: move node to tail
    - put: add to tail; if over capacity, remove from head
"""

class DLLNode:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}          # key -> node

        # Sentinels (dummy head and tail)
        self.head = DLLNode()    # LRU end
        self.tail = DLLNode()    # MRU end
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: DLLNode) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _insert_tail(self, node: DLLNode) -> None:
        """Insert before tail (most recently used position)."""
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self._remove(node)
        self._insert_tail(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self._remove(self.cache[key])
        node = DLLNode(key, value)
        self.cache[key] = node
        self._insert_tail(node)

        if len(self.cache) > self.cap:
            # Evict LRU (node after head sentinel)
            lru = self.head.next
            self._remove(lru)
            del self.cache[lru.key]


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1       # returns 1
    cache.put(3, 3)                # evicts key 2
    assert cache.get(2) == -1      # not found
    cache.put(4, 4)                # evicts key 1
    assert cache.get(1) == -1      # not found
    assert cache.get(3) == 3       # returns 3
    assert cache.get(4) == 4       # returns 4
    print("✅ All tests passed!")
