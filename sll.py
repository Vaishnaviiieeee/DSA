class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

head = None        

def insert_begin(x):
    global head
    n = Node(x)
    n.next = head
    head = n

def insert_end(x):    
    global head
    n = Node(x)
    if head is None:
        head = n
        return
    t = head
    while t.next:
        t=t.next
    t.next = n

def delete(x):
    global head
    if head is None:
        return
    if head.data == x:
        head = head.next
        return
    t = head
    while t.next and t.next.data !=x:
        t = t.next
    if t.next:
        t.next = t.next.next
def search(x):
    t = head
    while t:
        if t.data == x:
            return True
        t = t.next
        return False
def display():
    t = head
    while t:
        print(t.data, end = "->")
        t = t.next
    print("None") 

print("Insert at end:")
insert_end(10)
insert_end(20)
display()

print("Insert at Begining:")

insert_begin(5)
display()

print("Deletion:")
delete(10)
display()

print("Searching Node")
print(search(5))
