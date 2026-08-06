class Tree:
    def __init__(self,data):
        self.data=data
        self.children=[]
        self.parent=None

    def add_child(self,child):
        child.parent=self
        self.children.append(child)

    def print_tree(self):
        print(self.data,end="-->")

        for child in self.children:
            child.print_tree()


root=Tree("Arti")
child1=Tree("Trisha")
child2=Tree("Trupti")
root.add_child(child1)
root.add_child(child2)
print(root.data)
print(root.children[0].data)
print(root.children[1].data)
print(root.children[0].parent.data)
print(root.children[1].parent.data)
print(root.print_tree())
    