class ListNode:
    def __init__(self, value):
        self.value = value
        self.next = None


def has_cycle(head):
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False
             

node1 = ListNode(20)
node2 = ListNode(30)
node3 = ListNode(40)
node4 = ListNode(60)
node5 = ListNode(80)

node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5
node5.next = node3  

print(has_cycle(node1))

a = ListNode(6)
b = ListNode(4)
c = ListNode(2)
d = ListNode(8)

a.next = b
b.next = c
c.next = d

print(has_cycle(a))

