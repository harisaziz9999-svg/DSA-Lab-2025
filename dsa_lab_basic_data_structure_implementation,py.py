# -*- coding: utf-8 -*-
"""
Created on Wed Oct  1 19:27:38 2025

@author: Administrator
"""

class Stack:
    def __init__(self):
        self.items = []   

    def push(self, item):
      
        self.items.append(item)

    def pop(self):
       
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
       
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
       
        return len(self.items) == 0

    def size(self):
       
        return len(self.items)


# ✅ Testing
if __name__ == "__main__":
    s = Stack()
    print("Empty?", s.is_empty())   # True
    s.push(10)
    s.push(20)
    s.push(30)
    print("Top:", s.peek())         # 30
    print("Pop:", s.pop())          # 30
    print("Now Top:", s.peek())     # 20
    print("Size:", s.size())        # 2
