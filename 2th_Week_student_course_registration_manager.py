
from typing import TypeVar, Generic, List, Dict, Any, Optional

T = TypeVar('T')


class RegistrationManager:
    def __init__(self):
        self.students: Dict[int, Dict[str, Any]] = {}

    def add_student(self, student_id: int, name: str) -> None:
        if student_id in self.students:
            raise ValueError("Student ID already exists.")
        self.students[student_id] = {"name": name, "courses": set()}

    def register_course(self, student_id: int, course: str) -> None:
        if student_id not in self.students:
            raise KeyError("Student not found.")
        self.students[student_id]["courses"].add(course)

    def drop_course(self, student_id: int, course: str) -> None:
        if student_id not in self.students:
            raise KeyError("Student not found.")
        self.students[student_id]["courses"].discard(course)

    def search_student(self, student_id: int) -> Optional[Dict[str, Any]]:
        return self.students.get(student_id)

    def all_unique_courses(self) -> set:
        all_courses = set()
        for data in self.students.values():
            all_courses.update(data["courses"])
        return all_courses

    def students_in_course(self, course: str) -> List[str]:
        return [
            data["name"]
            for data in self.students.values()
            if course in data["courses"]
        ]

    def sorted_students_by_name(self) -> List[Dict[str, Any]]:
        return sorted(
            [{"id": sid, **data} for sid, data in self.students.items()],
            key=lambda s: s["name"],
        )


def homework_registration_manager():
    print("\n===== Homework: Student Course Registration Manager =====")
    manager = RegistrationManager()

    manager.add_student(101, "Ahmad")
    manager.add_student(102, "Sara")
    manager.add_student(103, "Ali")

    manager.register_course(101, "CS101")
    manager.register_course(101, "CS102")
    manager.register_course(102, "CS102")
    manager.register_course(103, "CS103")

    print("All unique courses:", manager.all_unique_courses())
    print("Students in CS102:", manager.students_in_course("CS102"))

    print("Sorted students by name:")
    for student in manager.sorted_students_by_name():
        print(f"  {student['id']}: {student['name']}")

    found = manager.search_student(102)
    print(f"Search result for 102: {found}")

    # Explain collection choices
    print("\nWhy these collections?")
    print("- dict: fast lookup of students by ID")
    print("- set: naturally prevents duplicate course registration")

if __name__ == "__main__":
    homework_registration_manager()