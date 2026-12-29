"""OOP, file handling, and error handling.

Is file ko run karne ke liye:
    python lessons/02_oop_files.py

venv aur pip setup ke liye project root ka README.md dekhein.
"""


# ============================================================
# 1) OOP: class aur objects
# ============================================================

class Student:
    """Student class ka har object apna naam aur marks rakhta hai."""

    def __init__(self, name, marks):
        # __init__ object bante waqt chalta hai.
        self.name = name
        self.marks = marks

    def average(self):
        """Marks ka average return karta hai."""
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)

    def show_report(self):
        print(f"Student: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Average: {self.average():.2f}")


def demonstrate_oop():
    print("=== OOP: class aur object ===")
    # student1 aik object/instance hai jo Student class se bana hai.
    student1 = Student("Ali", [80, 90, 75])
    student1.show_report()


# ============================================================
# 2) File handling: file mein likhna aur parhna
# ============================================================

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"

def demonstrate_file_handling():
    print("\n=== File handling ===")
    DATA_DIR.mkdir(exist_ok=True)
    file_name = DATA_DIR / "student_notes.txt"

    # with block file ko kaam khatam hone par khud close karta hai.
    # "w" ka matlab write; purana content replace ho jata hai.
    with open(file_name, "w", encoding="utf-8") as file:
        file.write("Python file handling seekh raha hoon.\n")
        file.write("with block file ko automatically close karta hai.\n")

    # "r" ka matlab read; file ka text parhte hain.
    with open(file_name, "r", encoding="utf-8") as file:
        contents = file.read()

    print(f"{file_name} mein yeh likha hai:")
    print(contents, end="")

    # Mazeed lines jorne ke liye mode "a" (append) istemal hota hai.
    with open(file_name, "a", encoding="utf-8") as file:
        file.write("Yeh line baad mein add hui.\n")
    print("Append mode se aik extra line add kar di.")


# ============================================================
# 3) Error handling: ghalti ko sambhalna
# ============================================================

def safe_divide(a, b):
    """Division karta hai; zero ya invalid input par friendly message deta hai."""
    try:
        return float(a) / float(b)
    except ZeroDivisionError:
        print("Error: zero se divide nahi kar sakte.")
    except ValueError:
        print("Error: dono inputs numbers hone chahiye.")
    return None


def demonstrate_error_handling():
    print("\n=== Error handling ===")
    result = safe_divide("10", "2")
    print("10 / 2 =", result)

    # Yeh case jaan boojh kar ghalti dikhata hai; program band nahi hota.
    result = safe_divide("10", "0")
    print("Zero division ka result:", result)

    # File na mile to FileNotFoundError ko handle karne ka example.
    try:
        missing_file = DATA_DIR / "missing_file.txt"
        with open(missing_file, "r", encoding="utf-8") as file:
            print(file.read())
    except FileNotFoundError:
        print("File nahi mili; program phir bhi chalta raha.")


def main():
    demonstrate_oop()
    demonstrate_file_handling()
    demonstrate_error_handling()


if __name__ == "__main__":
    main()


