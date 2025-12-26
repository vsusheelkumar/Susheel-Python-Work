class Queue:
    def __init__(self):
        self.queue = []
    
    def enqueue(self,element):
        self.queue.append(element)
    
    def dequeue(self):
        if self.isEmpty():
            return "Queue is empty"
        return self.queue.pop(0)
    
    def peek(self):
        if self.isEmpty():
            return "Queue is empty"
        return self.queue[0]
    
    def isEmpty(self):
        return len(self.queue) == 0  # returns True of False boolean
    
    def size(self):
        return len(self.queue)

susheel = Queue()
susheel.enqueue(10)
susheel.enqueue(20)
susheel.enqueue(30)
print("Queue:", susheel.queue)

susheel.dequeue()
print("Queue:", susheel.queue)

print(susheel.peek())
print(f"Length of Queue is: {susheel.size()}")


