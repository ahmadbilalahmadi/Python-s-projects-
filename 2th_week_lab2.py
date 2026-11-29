from typing import TypeVar, Generic, List, Dict, Any, Optional
T = TypeVar('T')
def lab_2_course_registration():
    print("\n===== Lab 2: Course Registration Data Model =====")
    students: Dict[int, Dict[str, Any]] = {
        101: {"name": "Ahmad", "courses": {"CS201", "CS202"}},
        102: {"name": "Sara", "courses": {"CS202", "CS203"}},
    }

    students[101]["courses"].add("CS203")
    students[102]["courses"].discard("CS203")

    a = students[101]["courses"]
    b = students[102]["courses"]
    print(f"Common courses (Intersection): {a & b}")

    all_courses = set()
    for data in students.values():
        all_courses |= data["courses"]
    print(f"All unique courses (Union): {all_courses}")


class Stack(Generic[T]):

    def __init__(self) -> None:
        self._items: List[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if not self._items:
            raise IndexError("Stack is empty")
        return self._items.pop()

    # Student Task additions
    def peek(self) -> Optional[T]:
        """Return the top element without removing it."""
        if not self._items:
            return None
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def size(self) -> int:
        return len(self._items)


def advanced_exercise_stack():
    print("\n===== Advanced Exercise: Generic Stack =====")

    stack_int: Stack[int] = Stack()
    stack_int.push(10)
    stack_int.push(20)
    print(f"Stack[int] size: {stack_int.size()}, peek: {stack_int.peek()}")
    print(f"Popped: {stack_int.pop()}")
    print(f"Is empty? {stack_int.is_empty()}")

    stack_str: Stack[str] = Stack()
    stack_str.push("Ahmad")
    stack_str.push("Sara")
    print(f"Stack[str] peek: {stack_str.peek()}")

    try:
        stack_str.pop()
        stack_str.pop()
        stack_str.pop()
    except IndexError as e:
        print(f"Caught expected error: {e}")

    print("Benefit of Generic[T]: It preserves type information, so IDE/type-checker")
    print("knows Stack[int].pop() returns int, not Any/object.")
if __name__ == "__main__":
    lab_2_course_registration()
    advanced_exercise_stack()