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
            if ((p.next is not None) and (key>=p.next.key)):  # if (next key is not INFINITY) and (k >= next key)
                p = p.next                                    # then go next one right
            else:                                             # else go down one level
                if (p.below is not None):
                    p = p.below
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
