# -*- coding: utf-8 -*-
"""
Created on Thu Sep 25 14:19:17 2025

@author: Administrator
"""


class Node:
    def __init__(self, item, next=None):
        self.item = item   
        self.next = next   



class SLList:
    def __init__(self):
        
        self.sentinel = Node(None, None)
       
        self.length = 0

    def insert_first(self, item):
        
        new_node = Node(item, self.sentinel.next)  
        self.sentinel.next = new_node              
        self.length += 1

    def insert_last(self, item):
       
        current = self.sentinel
        
        while current.next is not None:
            current = current.next
       
        current.next = Node(item)
        self.length += 1

    def insert_at(self, i, item):
        
        if i < 0 or i > self.length:
            print("Index out of bounds")
            return

        current = self.sentinel
        
        for _ in range(i):
            current = current.next

       
        new_node = Node(item, current.next)
        current.next = new_node
        self.length += 1

    def get_first(self):
      
        if self.sentinel.next is None:
            return None
        return self.sentinel.next.item

    def __len__(self):
       
        return self.length

   


# ✅ Example Usage (You can remove this part if only submission is needed)
if __name__ == "__main__":
    lst = SLList()

    lst.insert_first(10)
    lst.insert_first(5)
    lst.insert_last(20)
    lst.insert_at(1, 15)  # insert 15 at index 1

    print("List contents:", lst.to_list())   # [5, 15, 10, 20]
    print("First element:", lst.get_first()) # 5
    print("Length:", len(lst))               # 4

        
        
        
        