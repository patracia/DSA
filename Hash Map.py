# Hash Map
class Hashtable:
    def __init__(self):
        self.MAX=10
        self.arr=[[] for i in range(self.MAX)]

    def hash_function(self,key):
        h=0
        for char in key:
            h+=ord(char)
        return (h % self.MAX)

    def add(self,key,value):
        p=self.hash_function(key)
        for i,element in enumerate(self.arr[p]):
            if len(element)==2 and element[0]==key:
                self.arr[p][i]=(key,value)
                break
        else:
            self.arr[p].append((key,value))

    def print_hash_table(self):
        print(self.arr)

    def get_value(self,key):
        for i,element in enumerate(self.arr[self.hash_function(key)]):
            if element[0]==key:
                print(element[1])
                break


    def delete(self,key):
        for i,element in enumerate(self.arr[self.hash_function(key)]):
            if element[0]==key:
                del self.arr[self.hash_function(key)][i]
                break


    def __getitem__(self, key):
        h=self.hash_function(key)
        for element in self.arr[h]:
            if element[0]==key:
                print( element[1])
                break





    # def get_key(self, value):
    #     for item in self.arr:
    #        if item is not None and item[1] == value:
    #             print(item[0])
    #             break

            

cls=Hashtable()
cls.add('march 6',130)
cls.add('march 17',459)
cls.add('march 18',900)
cls.add('march 19',720)
cls.print_hash_table()  
cls.get_value('march 6')
# cls.get_key(130)
cls.delete('march 6') 
        





