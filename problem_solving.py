class ListNode:
    """A class to define a linked list to be used for #206."""

    def __init__(self, item: str, next: "ListNode | None" = None) -> None:
        self.item = item
        self.next = next


def fibonacci(n: int) -> int:
    """Calculate fibonacci number of a given value n using the mathematical
    formula of the Fibonacci Sequence."""
    if n == 0 or n == 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


def power_of_two(n: float) -> bool:
    """Determine if a given value is a power of 2 using a constant division
    call stack that executes once n is less than or equal to 1."""
    if n == 1:
        return True
    elif n < 1:
        return False
    else:
        return power_of_two(n / 2)


def reverse_linked_list(list_node: ListNode | None) -> None:
    """Reverse a given ListNode-created linked list by using recursive
    call stacks that pile until the end of the linked list is reached."""
    if not list_node:
        return
    reverse_linked_list(list_node.next)
    print(list_node.item)


def add_digits(n: int) -> int | str:
    """Add the digits of a number, and add the digits of the subsequent number, and this cycle continues until
    a base case is reached that stops the piling of the call stack once there is only one digit."""
    if n < 0:
        return "Please enter a nonnegative integer"
    elif n == 0:
        return 0
    elif n < 10:
        return n
    else:
        return add_digits(sum(map(int, str(n))))


class_roster = ["Chase", "Shridha", "Zongyou", "Keisy"]
last_index: ListNode | None = None
for student in reversed(class_roster):
    last_index = ListNode(student, last_index)

print(fibonacci(4))
print(power_of_two(16))
print(power_of_two(13))
reverse_linked_list(last_index)
print(add_digits(356))
