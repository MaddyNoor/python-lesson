"""Python basics: variables, loops, functions, lists, and dictionaries.

Run from the project root: python lessons/01_python_basics.py
"""


def show_basics():
    # 1) Variables: naam ke zariye values ko store karte hain.
    student_name = "Ali"
    age = 18
    is_learning_python = True

    print("=== Variables ===")
    print(f"Mera naam {student_name} hai, meri age {age} hai.")
    print(f"Python seekh raha hoon: {is_learning_python}")

    # 2) List: aik variable mein multiple values, order ke saath.
    subjects = ["Python", "Math", "English"]
    print("\n=== List ===")
    print("Pehla subject:", subjects[0])  # Index 0 se shuru hota hai.

    # for loop list ki har value par aik dafa chalta hai.
    print("Tamam subjects:")
    for subject in subjects:
        print("-", subject)

    # while loop tab tak chalta hai jab tak condition True ho.
    print("\nCounting:")
    count = 1
    while count <= 3:
        print(count)
        count += 1  # count = count + 1

    # 3) Dictionary: key:value pairs, jaise kisi shakhs ka record.
    student = {
        "name": student_name,
        "age": age,
        "city": "Lahore",
    }
    print("\n=== Dictionary ===")
    print("Naam:", student["name"])
    print("Shehar:", student["city"])
    print("Age:", student["age"])

    # 4) Function: reusable code. Input parameter se aata hai.
    print("\n=== Function ===")
    message = make_greeting(student["name"])
    print(message)


def make_greeting(name):
    """Name le kar greeting return karta hai."""
    return f"Assalam-o-alaikum, {name}! Python mein khush aamdeed."


def calculate_average(numbers):
    """Numbers ki list ka average nikalta hai."""
    if len(numbers) == 0:
        return 0

    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)


def mini_program():
    """List, dictionary, loop aur function ka chhota combined example."""
    marks = [80, 90, 75]
    report = {
        "student": "Ali",
        "marks": marks,
        "average": calculate_average(marks),
    }

    print("\n=== Mini program: marks report ===")
    print("Student:", report["student"])
    print("Marks:")
    for mark in report["marks"]:
        print("-", mark)
    print("Average:", report["average"])


if __name__ == "__main__":
    show_basics()
    mini_program()
