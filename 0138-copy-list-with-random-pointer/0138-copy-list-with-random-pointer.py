"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""
from collections import defaultdict

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        copy = defaultdict(lambda : Node(0))
        copy[None] = None
        curr = head
        while curr:
            copy_node = copy[curr]
            copy_node.val = curr.val
            copy_node.next = copy[curr.next]
            copy_node.random = copy[curr.random]
            curr = curr.next
        return copy[head]
