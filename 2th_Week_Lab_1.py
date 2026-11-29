
from typing import TypeVar, Generic, List, Dict, Any, Optional

T = TypeVar('T')


def lab_1_collection_operations():
    print("\n===== Lab 1: Collection Operations =====")

    scores: List[int] = [85, 42, 78, 91, 60, 55, 88, 72, 95, 60]
    print(f"Original scores: {scores}")

    print(f"Min: {min(scores)}, Max: {max(scores)}, Average: {sum(scores) / len(scores):.2f}")

    passing_scores: List[int] = [s for s in scores if s >= 60]
    print(f"Passing scores (>=60): {passing_scores}")

    unique_scores: set = set(scores)
    print(f"Unique scores set: {unique_scores}")
    print("Explanation: The set removed duplicate values (e.g., 60 appeared twice).")

    students_dict: Dict[int, str] = {101: "Ahmad", 102: "Sara", 103: "Ali", 104: "Maryam"}

    search_id = 102
    if search_id in students_dict:
        print(f"Search result for ID {search_id}: {students_dict[search_id]}")

    student_records: List[Dict[str, Any]] = [
        {"id": 101, "name": "Ahmad", "score": 85},
        {"id": 102, "name": "Sara", "score": 95},
        {"id": 103, "name": "Ali", "score": 60},
    ]
    sorted_records = sorted(student_records, key=lambda s: s["score"], reverse=True)
    print("Sorted by score (descending):")
    for record in sorted_records:
        print(f"  {record['name']}: {record['score']}")

    names = ["Ahmad", "Sara", "Ali"]
    ids = [101, 102, 103]
    print("Enumerate + Zip:")
    for index, (sid, name) in enumerate(zip(ids, names), start=1):
        print(f"  {index}. ID: {sid}, Name: {name}")
if __name__ == "__main__":
    lab_1_collection_operations()