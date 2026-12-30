class Node:
    def __init__(self, val, next_node = None, prev_node = None):
        self.val = val
        self.next = next_node


class LinkedList:
    
    def __init__(self):
        self.length = 0
        self.head = None
        self.tail = None
    
    def get(self, index: int) -> int:


        if index < 0 or index >= self.length:
            return -1
        else:
            temp = self.head
            for i in range(index):
                temp = temp.next
            return temp.val

    def insertHead(self, val: int) -> None:
        newNode = Node(val)
        if self.head != None:
            copyHead = self.head
            self.head = newNode
            newNode.next = copyHead
        else:
            self.head = newNode
            self.tail = self.head
        self.length += 1

    def insertTail(self, val: int) -> None:
        newNode = Node(val)
        if self.tail == None:
            self.head = newNode
            self.tail = newNode
        else:
            self.tail.next = newNode
            self.tail = newNode
        self.length += 1

    def remove(self, index: int) -> bool:
        if index < 0 or index >= self.length:
            return False
        else:
            if index == 0:
                self.head = self.head.next

                if self.head == None:
                    self.tail = None

            else:
                i = 0
                temp = self.head
                while i < index - 1:
                    temp = temp.next
                    i += 1

                if temp.next == self.tail:
                    self.tail = temp
                temp.next = temp.next.next

            self.length -= 1

            return True

    def getValues(self) -> List[int]:
        i = 0
        ls = [0] * self.length
        current = self.head
        while i < self.length:
            ls[i] = current.val
            current = current.next
            i += 1

        return ls