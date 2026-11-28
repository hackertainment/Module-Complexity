import math
import random
from dataclasses import dataclass

@dataclass
class Node:
    key = None
    prev = None  # <__main__.Node object>
    next = None  # <__main__.Node object>
    above = None  # <__main__.Node object>
    below = None  # <__main__.Node object>

# https://brilliant.org/wiki/skip-lists/
# https://upload.wikimedia.org/wikipedia/commons/8/86/Skip_list.svg
class SkipList:
    def __init__(self):
        dummy = Node()
        dummy.key = -math.inf
        self.heads = [dummy]  # array of <__main__.Node object>
        '''
        p = None
        dummy = Node()
        dummy.key = -math.inf
        dummy.below = self.heads[0]
        self.heads[0].above = dummy
        self.heads.append(dummy)
        q = None
        dummy = Node()
        dummy.key = -math.inf
        dummy.below = self.heads[1]
        self.heads[1].above = dummy
        self.heads.append(dummy)
        r = None
        for i in range(70, 0, -10):
            node = Node()
            node.key = i
            node.next = p
            if (p is not None):
                p.prev = node
            p = node
            if (p.key==10 or p.key==30 or p.key==50 or p.key==70):
                node = Node()
                node.key = i
                node.next = q
                node.below = p
                p.above = node
                if (q is not None):
                    q.prev = node
                q = node
            if (p.key==30 or p.key==50):
                node = Node()
                node.key = i
                node.next = r
                node.below = q
                q.above = node
                if (r is not None):
                    r.prev = node
                r = node
        self.heads[0].next = p
        self.heads[1].next = q
        self.heads[2].next = r
        '''

    def __str__(self):
        levels = []
        for i in range(0, len(self.heads)):
            levels.append("None <- HEAD["+str(i)+"]:"+str(self.heads[i].key))
            p = self.heads[i].next
            while (p is not None):
                padding = "="*(levels[0].find("<=> "+str(p.key)+" ")-len(levels[i])) if i>0 else "="
                levels[i] = levels[i]+" <"+padding+"> "+str(p.key)
                p = p.next
            padding = "-"*(levels[0].find("-> None")-len(levels[i])) if i>0 else "-"
            levels[i] = levels[i]+" "+padding+"> None"
        return ("\n".join(reversed(levels)))

    def __contains__(self, key):
        return (key==(self.search(key).key))

    def to_list(self):
        keys = []
        p = self.heads[0].next
        while (p is not None):
            keys.append(p.key)
            p = p.next
        return keys

    def search(self, key):
        level = len(self.heads)-1
        p = self.heads[level]
        while ((p.below is not None) or ((p.next is not None) and (key>=p.next.key))):  # while (not reaching bottom level) or (can still move right)
            #print(p.key, end=" ")
            if ((p.next is not None) and (key>=p.next.key)):  # if (next key is not INFINITY) and (k >= next key)
                p = p.next                                    # then go next one right
                #print(">", end=" ")
            else:                                             # else go down one level
                if (p.below is not None):
                    p = p.below
                    #print("v", end=" ")
        #print()
        return p

    def insert(self, key):
        # start insertion at bottom level
        p = self.search(key)
        q = None
        coinflip = True
        while coinflip:
            # insert new node after p
            node = Node()
            node.key = key
            node.next = p.next
            node.prev = p
            p.next = node
            if (node.next is not None):
                node.next.prev = node
            node.below = q
            if (q is not None):
                q.above = node
            q = node
            # scan backwards until can move up or reaching dummy head
            while (p.above is None) and (p.prev is not None):
                p = p.prev
            coinflip = not bool(random.randint(0, 1))
            if (coinflip and (p.above is None)):  # if insertion will be above top level
                dummy = Node()                    # then create new level
                dummy.key = -math.inf
                dummy.below = p
                p.above = dummy
                self.heads.append(dummy)
            p = p.above

    def delete(self, key):
        # start deletion at (rightmost column of the) bottom level
        p = self.search(key)
        while (key==p.key):
            q = p.prev
            while (p is not None):
                if (p.next is not None):
                    p.next.prev = p.prev
                if (p.prev is not None):
                    p.prev.next = p.next
                p = p.above
            p = q
        # remove empty levels
        for i in range(len(self.heads)-1, 0, -1):
            if (self.heads[i].next is None):
                self.heads.pop(i)


if __name__ == "__main__":
    print(SkipList())
    print(SkipList().to_list())
    sl = SkipList()
    sl.insert(30)  # insert into empty list
    sl.insert(70)  # insert at tail
    sl.insert(50)  # insert at middle
    sl.insert(10)  # insert at head
    sl.insert(30)  # insert duplicate
    sl.insert(40)
    #sl.insert(20)
    #sl.insert(60)
    print(sl.to_list())
    print(sl)
    sl.delete(50)  # delete at middle
    sl.delete(30)  # delete duplicate
    sl.delete(10)  # delete at head
    sl.delete(70)  # delete at tail
    sl.delete(40)  # delete last node
    print(sl.to_list())
    print(sl)
    '''
    for i in range(5, 80, 5):
        p = sl.search(i)
        print("search", "key="+str(i), "found", "p="+str(p.key))
    '''
    sl = SkipList()
    sl.insert("a")
    print(sl.to_list())
    print(sl)
