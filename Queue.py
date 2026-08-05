from collections import deque
class Queue:
    def __init__(self):
        self.q=deque()

    def insert(self,value):
        self.q.appendleft(value)

    def remove(self):
        return self.q.pop() 

    def is_empty(self):
        return len(self.q)==0

    def length(self):
        return len(self.q)

    def front(self):
        return self.q[-1]

    def back(self):
        return self.q[0]

c=Queue()
c.insert(12)
c.insert(13)
c.insert(14)
c.insert(15)
print(c.length())
print(c.front())
print(c.back())
print(c.remove())
print(c.is_empty())

