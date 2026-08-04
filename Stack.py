from collections import deque

class Stack:
    def __init__(self):
        self.container=deque()

    def add(self,value):
        self.container.append(value)

    def remove(self):
        return self.container.pop()

    def peek(self):
        return self.container[-1]

    def length(self):
        return len(self.container)

    def is_empty(self):
        return len(self.container)==0

s=Stack()
s.add(522150)
s.add(654)
s.add(7)
s.add(84686)
print(s.length())
print(s.peek())
print(s.remove())
print(s.is_empty())


