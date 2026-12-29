"""NumPy basics: arrays, indexing, broadcasting, and operations.

Pehle VS Code ke PowerShell terminal mein project root se dependencies install karein:
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

Phir chalayein:
    python lessons/03_numpy_basics.py
"""

import numpy as np


def arrays_and_shapes():
    print("=== Arrays ===")

    # Python list ko NumPy array mein badalna.
    numbers = np.array([10, 20, 30, 40])
    print("1D array:", numbers)
    print("Data type:", numbers.dtype)
    print("Shape:", numbers.shape)  # 4 values, yani aik dimension mein 4 items

    # 2D array: rows aur columns wali table.
    marks = np.array([[80, 90, 75], [65, 88, 92]])
    print("\n2D array (marks):\n", marks)
    print("Shape (rows, columns):", marks.shape)

    # Common array banane ke tareeqe.
    print("Zeros:", np.zeros(3))
    print("One se pehle ke numbers:", np.arange(0, 5))


def indexing_and_slicing():
    print("\n=== Indexing aur slicing ===")
    values = np.array([5, 10, 15, 20, 25])

    # Index 0 se start hota hai; -1 aakhri item hota hai.
    print("Pehla item values[0]:", values[0])
    print("Aakhri item values[-1]:", values[-1])
    print("Index 1 se 3 tak (3 shamil nahi):", values[1:3])

    grid = np.array([[1, 2, 3], [4, 5, 6]])
    print("\nGrid:\n", grid)
    print("Row 0, column 1 (grid[0, 1]):", grid[0, 1])
    print("Pehli row:", grid[0, :])
    print("Aakhri column:", grid[:, -1])


def basic_operations():
    print("\n=== Basic operations ===")
    a = np.array([1, 2, 3])
    b = np.array([10, 20, 30])

    # NumPy har matching position par operation karta hai.
    print("a + b:", a + b)
    print("b - a:", b - a)
    print("a * b:", a * b)
    print("b / 10:", b / 10)
    print("a squared:", a ** 2)
    print("Total:", np.sum(b))
    print("Average:", np.mean(b))

    # Boolean condition se sirf matching values lena.
    print("b mein 15 se baray values:", b[b > 15])


def broadcasting():
    print("\n=== Broadcasting ===")
    marks = np.array([[70, 80, 90], [60, 75, 85]])

    # Aik scalar har array value mein add hota hai.
    print("Har mark mein 5 add:\n", marks + 5)

    # 1D array (3 values) har row ke 3 columns ke saath apply hota hai.
    bonus_by_subject = np.array([1, 2, 3])
    print("Har subject ka alag bonus:\n", marks + bonus_by_subject)

    # Broadcasting tab hoti hai jab dimensions compatible hon.
    # Yahan (2, 3) array mein (3,) vector dono rows par apply hota hai.
    print("Marks ka shape:", marks.shape)
    print("Bonus ka shape:", bonus_by_subject.shape)


def main():
    arrays_and_shapes()
    indexing_and_slicing()
    basic_operations()
    broadcasting()


if __name__ == "__main__":
    main()
