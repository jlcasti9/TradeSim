import linkedlist

if __name__ == "__main__":
    ll = linkedlist.LinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    print("Linked List after appending 1, 2, 3:")
    print(ll)

    # find data 2
    current = ll.head
    while current:
        if current.data == 2:
            ll.remove(current)
            break
        current = current.next

    print("Linked List after removing 2:")
    print(ll)
