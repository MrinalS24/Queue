class Queue():
    def __init__(self, limit):
        self.head = -1
        self.tail = -1
        self.limit = limit
        self.q_list = [None] * self.limit
    
    def is_empty(self):
        return self.head == -1 
    
    def is_full(self):
        return self.tail == self.limit - 1
    
    def enqueue(self):
        if self.is_full():
            print("Cannot add Value, Queue is full")
            return 
        
        enter_data = input("Enter data: ")
        if self.is_empty():
            self.head = 0
            self.tail = 0
        
        else:
            self.tail += 1

        self.q_list[self.tail] = enter_data
        print("value inserted")

    
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty, cannot remove any value")
            return
        
        print(self.q_list[self.head])
        self.q_list[self.head] = None
        if self.head == self.tail:
            self.head = -1
            self.tail = -1
        
        else:
            self.head += 1
    

    def display(self):
        print(self.q_list)
        print(f"Head = {self.head}")
        print(f"Tail = {self.tail}")




queue_people = Queue(5)

queue_people.enqueue()
queue_people.enqueue()
queue_people.enqueue()

queue_people.display()

queue_people.dequeue()
queue_people.dequeue()

queue_people.display()

queue_people.dequeue()

queue_people.display()






