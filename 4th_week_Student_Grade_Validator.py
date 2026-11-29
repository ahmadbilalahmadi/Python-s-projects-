class InvalidGradeError(Exception):
    def __init__(self, grade):
        self.grade = grade
        super().__init__(f"invalid grade: {grade}. must be between 0 and 100.")


def validate_grade(value):
    """validate a grade and return (is_valid, message)."""
    try:
        grade = float(value)
        if not 0 <= grade <= 100:
            raise InvalidGradeError(grade)
        return True, f"grade {grade} is valid."
    except ValueError:
        return False, "Error: grade must be a number."
    except InvalidGradeError as e:
        return False, str


def lab_2_grade_validator():
    print("\n===== practical lab 2: student grade validator =====")
    test_cases = ["85", "abc", "-5", "105", "100"]
    for value in test_cases:
        is_valid, message = validate_grade(value)
        print(f"input: {value!r} -> {message}")
if __name__ == "__main__":
    lab_2_grade_validator()