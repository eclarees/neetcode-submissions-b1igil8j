class Node:
    def __init__(self,data):
        self.data = data
        self.next = None 

class LinkedList:
    
    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index: int) -> int:
        ptr = self.head
        count = 0 
        while ptr:
            if count==index:
                return ptr.data
            count +=1 
            ptr = ptr.next 
        return -1


    def insertHead(self, val: int) -> None:
        node = Node(val)
        self.size +=1 
        node.next = self.head
        self.head = node 
        
    def insertTail(self, val: int) -> None:
        node = Node(val)
        if not self.head:
            self.head = node 
        else:
            ptr = self.head
            while ptr.next: 
                ptr = ptr.next 
            ptr.next = node
        self.size +=1 

    def remove(self, index: int) -> bool:
        if index<0 or index>=self.size:
            return False
        if index==0:
            self.head = self.head.next 
            self.size-=1
            return True 
        prev = self.head 
        ptr = self.head.next 
        count = 1
        while ptr:
            if count==index:
                prev.next = ptr.next
                self.size-=1
                return True 
            ptr = ptr.next 
            prev=prev.next
            count+=1

    def getValues(self) -> List[int]:
        ans = []
        ptr = self.head
        while ptr: 
            ans.append(ptr.data)
            ptr = ptr.next 
        return ans

        
