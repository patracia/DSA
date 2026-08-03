#Linked List 
class Node:
    def __init__(self, data=None,next=None):
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self,data):
        self.head = Node(data,self.head)
        
        
    def print(self):
        itr=self.head
        llstr=''
        while itr:
            llstr+=str(itr.data)+'-->'
            itr=itr.next
        print(llstr)

    def insert_at_end(self,data):
        if self.head is None:
            self.head=Node(data,None)
            return
        itr=self.head
        while itr.next:
            itr=itr.next
        itr.next=Node(data,None)

    def insert_values(self,data_list):
        self.head=None
        for data in data_list:
            self.insert_at_beginning(data)

    def length_of_ll(self):
        count=0
        itr=self.head
        while itr:
            count+=1
            itr=itr.next
        print(count)

    def remove_at_index(self,index):
        itr=self.head
        for i in range(index-1):
            itr=itr.next
        temp=itr.next
        itr.next=temp.next
        del temp

    def insert_at_index(self,index,data):
        itr=self.head
        if index==0:
            self.insert_at_beginning(data)
            return
        for i in range(index-1):
            itr=itr.next
        temp=itr.next
        itr.next=Node(data,temp)

    def insert_after_value(self,data_after,data_to_insert):
        itr=self.head
        while itr:
            if itr.data==data_after:
                temp=itr.next
                itr.next=Node(data_to_insert,temp)
                break
            itr=itr.next

    def remove_by_value(self,data):
        itr=self.head
        prev=None
        while itr:
            if itr.data==data:
                if prev is None:
                    self.head=itr.next
                else:
                    prev.next=itr.next
                break
            prev=itr
            itr=itr.next

    
        


cls=LinkedList()
cls.insert_at_beginning(5)
cls.insert_at_beginning(89)
cls.print()
cls.insert_at_end(23)
cls.print()
cls.remove_at_index(1)
cls.print()
cls.length_of_ll()
cls.insert_at_index(1,67)
cls.print()


