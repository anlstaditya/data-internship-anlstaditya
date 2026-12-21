"""
Day 3: Functions + Advanced Python Basics
Author: Aditya Pandurang Shejole
"""


def calculate_average(marks: list[float]) -> float:
    if not marks:
        raise ValueError("Marks list cannot be empty.")
    return sum(marks) / len(marks)


def calculate_max(marks: list[float]) -> float:
    if not marks:
        raise ValueError("Marks list cannot be empty.")
    return max(marks)


def calculate_min(marks: list[float]) -> float:
    if not marks:
        raise ValueError("Marks list cannot be empty.")
    return min(marks)


def calculate_percentage(marks: list[float], max_per_subject: float = 100.0) -> float:
    if not marks or max_per_subject <= 0:
        raise ValueError("Invalid marks or max marks per subject.")
    total_obtained = sum(marks)
    total_possible = len(marks) * max_per_subject
    return (total_obtained / total_possible) * 100.0


def calculate_grade(percentage: float) -> str:
    if percentage < 0 or percentage > 100:
        raise ValueError("Percentage must be between 0 and 100.")
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"


def main() -> None:
    raw_input_str = input("Enter marks separated by commas (e.g. 85, 90, 78, 88, 92): ").strip()

    try:
        # List comprehension + exception handling
        marks = [float(item.strip()) for item in raw_input_str.split(",") if item.strip()]
        if not marks:
            raise ValueError("No valid marks entered.")

        # Validate range using filter() + lambda
        invalid_marks = list(filter(lambda m: m < 0 or m > 100, marks))
        if invalid_marks:
            raise ValueError(f"Marks out of 0-100 range: {invalid_marks}")

        avg = calculate_average(marks)
        highest = calculate_max(marks)
        lowest = calculate_min(marks)
        percentage = calculate_percentage(marks)
        grade = calculate_grade(percentage)

        # map() + lambda example: bonus 2 grace marks (capped at 100)
        grace_marks = list(map(lambda m: min(100.0, m + 2.0), marks))

        # Dictionary comprehension for report summary
        summary = {
            "subjects_count": len(marks),
            "average": round(avg, 2),
            "highest": highest,
            "lowest": lowest,
            "percentage": round(percentage, 2),
            "grade": grade,
            "grace_marks": grace_marks,
        }

        print("\n--- Student Marks Report ---")
        for key, value in summary.items():
            print(f"{key}: {value}")

    except ValueError as err:
        print(f"Input Error: {err}")


if __name__ == "__main__":
    main()
