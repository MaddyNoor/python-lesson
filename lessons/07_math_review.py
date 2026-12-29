"""Review + math basics: linear algebra, probability, and statistics.

Run from the project root:
    python lessons/07_math_review.py

NumPy examples ko dekhte hue har result ka matlab samajhne ki koshish karein.
"""

import numpy as np


def linear_algebra():
    print("=== Linear algebra: vectors aur matrices ===")
    vector_a = np.array([2, 3])
    vector_b = np.array([4, 1])
    print("a:", vector_a, " b:", vector_b)
    print("Vector addition a + b:", vector_a + vector_b)
    print("Dot product a · b:", np.dot(vector_a, vector_b))

    # Matrix multiplication: pehli matrix ki columns = doosri ki rows.
    matrix_a = np.array([[1, 2], [3, 4]])
    matrix_b = np.array([[2, 0], [1, 2]])
    print("\nMatrix A:\n", matrix_a)
    print("A @ B:\n", matrix_a @ matrix_b)

    # Linear equations A x = b ko solve karna.
    # x + 2y = 5; 3x + 4y = 11 -> x=1, y=2
    coefficients = np.array([[1, 2], [3, 4]])
    answers = np.array([5, 11])
    solution = np.linalg.solve(coefficients, answers)
    print("Equation solution [x, y]:", solution)


def probability():
    print("\n=== Probability ===")
    # Fair six-sided die ke tamam equally likely outcomes.
    outcomes = np.arange(1, 7)
    even = outcomes % 2 == 0
    greater_than_four = outcomes > 4

    p_even = np.mean(even)
    p_greater_than_four = np.mean(greater_than_four)
    p_both = np.mean(even & greater_than_four)
    print("P(even):", p_even, "= 1/2")
    print("P(number > 4):", p_greater_than_four, "= 1/3")
    print("P(even and > 4):", p_both, "= 1/6")
    print("P(even | > 4):", p_both / p_greater_than_four, "= 1/2")

    # Simulation estimate ko theoretical probability se compare karo.
    rng = np.random.default_rng(seed=7)
    rolls = rng.integers(1, 7, size=10_000)
    estimated_probability = np.mean(rolls % 2 == 0)
    print("10,000 rolls mein even ka estimated chance:", estimated_probability)


def statistics():
    print("\n=== Statistics ===")
    scores = np.array([60, 70, 70, 80, 100])
    print("Scores:", scores)
    print("Mean (average):", np.mean(scores))
    print("Median (beech ki value):", np.median(scores))
    print("Standard deviation (spread):", round(float(np.std(scores)), 2))
    print("Minimum:", np.min(scores), "Maximum:", np.max(scores))
    sco=np.array([2,4,6])
    print("MY (average):", np.mean(sco))
    print("Median (beech ki value):", np.median(sco))




def review_questions():
    print("\n=== Quick review ===")
    print("1. [1, 2] + [3, 4] ka result kya hoga?")
    print("2. Fair die par 6 aane ki probability kya hai?")
    print("3. [2, 4, 6] ka mean aur median kya hain?")
    print("Pehle khud jawab do; phir upar ke examples se apna tareeqa check karo.")


def main():
    linear_algebra()
    probability()
    statistics()
    review_questions()


if __name__ == "__main__":
    main()
