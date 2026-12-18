
# ============================================================
# PYTHON PRACTICAL - TODAY'S COMPLETE CODE
# Topics: NumPy, Pandas, Seaborn, Matplotlib and RegEx
# ============================================================


# ------------------------------------------------------------
# 1. IMPORT LIBRARIES
# ------------------------------------------------------------

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import re


# ------------------------------------------------------------
# 2. LOAD CAR CRASHES DATASET
# ------------------------------------------------------------

# Load the built-in car_crashes dataset from Seaborn

crashes = sns.load_dataset("car_crashes")

# Display first five records
print("\n--- CAR CRASHES DATASET ---")
print(crashes.head())


# ------------------------------------------------------------
# 3. EXTRACT DATA AS NUMPY ARRAYS
# ------------------------------------------------------------

# Extract total and alcohol columns as NumPy arrays

total_np = crashes['total'].to_numpy()
alcohol_np = crashes['alcohol'].to_numpy()

print("\n--- NUMPY ARRAYS ---")

print("Total NumPy Array:")
print(total_np)

print("\nAlcohol NumPy Array:")
print(alcohol_np)


# ------------------------------------------------------------
# 4. CONVERT DATA INTO PANDAS SERIES
# ------------------------------------------------------------

# Convert alcohol column into Pandas Series

alcohol_series = pd.Series(crashes['alcohol'])

print("\n--- PANDAS SERIES ---")
print(alcohol_series)


# ------------------------------------------------------------
# 5. BASIC NUMPY OPERATIONS
# ------------------------------------------------------------

numbers = np.array([10, 20, 30, 40, 50])

print("\n--- NUMPY OPERATIONS ---")

print("Array:", numbers)
print("Sum:", np.sum(numbers))
print("Mean:", np.mean(numbers))
print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))


# ------------------------------------------------------------
# 6. GROUPING EXAMPLE
# ------------------------------------------------------------

text = "2025-12-16"

# (\d{4}) captures year
# (\d{2}) captures month
# (\d{2}) captures day

pattern = r"(\d{4}-(\d{2})-(\d{2}))"

result = re.search(pattern, text)

if result:
    print("\n--- GROUPING EXAMPLE ---")

    print("Group 0:", result.group(0))
    print("Group 1:", result.group(1))
    print("Group 2:", result.group(2))
    print("Group 3:", result.group(3))


# ------------------------------------------------------------
# 7. WORD BOUNDARY (\b)
# ------------------------------------------------------------

text = "Python is easy. I love Python programming."

# \b matches a word boundary

pattern = r"\bPython\b"

result = re.findall(pattern, text)

print("\n--- WORD BOUNDARY ---")
print(result)


# ------------------------------------------------------------
# 8. GREEDY MATCHING
# ------------------------------------------------------------

text = "<h1>Hello</h1><h2>Python</h2>"

# Greedy matching takes the longest possible match

pattern = r"<.*>"

result = re.findall(pattern, text)

print("\n--- GREEDY MATCHING ---")
print(result)


# ------------------------------------------------------------
# 9. NON-GREEDY MATCHING
# ------------------------------------------------------------

# Non-greedy matching takes the shortest possible match

pattern = r"<.*?>"

result = re.findall(pattern, text)

print("\n--- NON-GREEDY MATCHING ---")
print(result)


# ------------------------------------------------------------
# 10. CASE-INSENSITIVE MATCHING
# ------------------------------------------------------------

text = "Python PYTHON python"

# re.IGNORECASE ignores uppercase and lowercase differences

pattern = r"python"

result = re.findall(pattern, text, re.IGNORECASE)

print("\n--- CASE INSENSITIVE ---")
print(result)


# ------------------------------------------------------------
# 11. SEARCH FUNCTION
# ------------------------------------------------------------

text = "I am learning Python programming."

# Search finds the first matching occurrence

result = re.search(r"Python", text)

print("\n--- SEARCH FUNCTION ---")

if result:
    print("Found:", result.group())


# ------------------------------------------------------------
# 12. FINDALL FUNCTION
# ------------------------------------------------------------

text = "My marks are 75, 85, 90 and 95."

# Findall returns all matching numbers

result = re.findall(r"\d+", text)

print("\n--- FINDALL FUNCTION ---")
print(result)


# ------------------------------------------------------------
# 13. SUB FUNCTION
# ------------------------------------------------------------

text = "I like Java. Java is powerful."

# Substitute Java with Python

result = re.sub(r"Java", "Python", text)

print("\n--- SUB FUNCTION ---")
print(result)


# ------------------------------------------------------------
# 14. SPLIT FUNCTION
# ------------------------------------------------------------

text = "Apple, Banana, Mango, Orange"

# Split string wherever comma occurs

result = re.split(r",\s*", text)

print("\n--- SPLIT FUNCTION ---")
print(result)


# ------------------------------------------------------------
# 15. MOBILE NUMBER EXTRACTION
# ------------------------------------------------------------

text = "My mobile number is 9876543210"

# Extract a 10-digit mobile number

pattern = r"\b[6-9]\d{9}\b"

result = re.findall(pattern, text)

print("\n--- MOBILE NUMBER EXTRACTION ---")
print(result)


# ------------------------------------------------------------
# 16. DATE EXTRACTION
# ------------------------------------------------------------

text = "My joining date is 16-12-2025"

# Extract date in DD-MM-YYYY format

pattern = r"\b\d{2}-\d{2}-\d{4}\b"

result = re.findall(pattern, text)

print("\n--- DATE EXTRACTION ---")
print(result)


# ------------------------------------------------------------
# 17. TIME EXTRACTION
# ------------------------------------------------------------

text = "The class starts at 10:30 AM and ends at 01:30 PM"

# Extract time in HH:MM AM/PM format

pattern = r"\b\d{1,2}:\d{2}\s?(?:AM|PM)\b"

result = re.findall(pattern, text, re.IGNORECASE)

print("\n--- TIME EXTRACTION ---")
print(result)


# ------------------------------------------------------------
# 18. LOOKAHEAD
# ------------------------------------------------------------

text = "USD500 INR700 USD900 INR300"

# Find numbers followed by USD

pattern = r"\d+(?=\s*USD)"

result = re.findall(pattern, text)

print("\n--- LOOKAHEAD ---")
print(result)


# ------------------------------------------------------------
# 19. LOOKBEHIND
# ------------------------------------------------------------

# Find numbers preceded by USD

pattern = r"(?<=USD)\d+"

result = re.findall(pattern, text)

print("\n--- LOOKBEHIND ---")
print(result)


# ------------------------------------------------------------
# 20. MATPLOTLIB GRAPH
# ------------------------------------------------------------

# Create a simple line graph

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

plt.plot(x, y, marker='o')

plt.title("My First Graph")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.show()


# ------------------------------------------------------------
# 21. SEABORN GRAPH
# ------------------------------------------------------------

# Create a scatter plot using car crashes dataset

sns.scatterplot(
    data=crashes,
    x='alcohol',
    y='total'
)

plt.title("Alcohol vs Total Car Crashes")

plt.show()


# ------------------------------------------------------------
# END OF PROGRAM
# ------------------------------------------------------------

print("\nAll Python programs executed successfully!")
