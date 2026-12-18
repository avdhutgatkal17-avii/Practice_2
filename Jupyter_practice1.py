
# ============================================================
# CASE STUDY: STUDENT PERFORMANCE ANALYSIS SYSTEM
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
# 2. CREATE STUDENT DATASET
# ------------------------------------------------------------

# Creating student records using dictionary

students = {
    'Student_ID': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    'Name': [
        'Avdhut', 'Rahul', 'Priya', 'Sneha', 'Amit',
        'Rohan', 'Pooja', 'Karan', 'Neha', 'Sahil'
    ],
    'Age': [21, 22, 20, 21, 23, 22, 20, 21, 22, 23],
    'Gender': [
        'Male', 'Male', 'Female', 'Female', 'Male',
        'Male', 'Female', 'Male', 'Female', 'Male'
    ],
    'Python': [85, 78, 92, 88, 65, 72, 95, 81, 89, 76],
    'Java': [80, 75, 90, 85, 60, 70, 92, 78, 87, 73],
    'Database': [88, 82, 95, 90, 68, 75, 94, 85, 91, 79],
    'Attendance': [90, 75, 95, 88, 60, 70, 98, 85, 92, 78]
}

# Convert dictionary into Pandas DataFrame

df = pd.DataFrame(students)

print("\n--- COMPLETE STUDENT DATASET ---")
print(df)


# ------------------------------------------------------------
# 3. DISPLAY FIRST AND LAST RECORDS
# ------------------------------------------------------------

print("\n--- FIRST FIVE STUDENTS ---")
print(df.head())

print("\n--- LAST FIVE STUDENTS ---")
print(df.tail())


# ------------------------------------------------------------
# 4. EXTRACT DATA USING NUMPY
# ------------------------------------------------------------

# Extract Python marks as NumPy array

python_np = df['Python'].to_numpy()

# Extract Java marks as NumPy array

java_np = df['Java'].to_numpy()

# Extract Database marks as NumPy array

database_np = df['Database'].to_numpy()

print("\n--- NUMPY ARRAYS ---")

print("Python Marks:", python_np)
print("Java Marks:", java_np)
print("Database Marks:", database_np)


# ------------------------------------------------------------
# 5. NUMPY MATHEMATICAL OPERATIONS
# ------------------------------------------------------------

print("\n--- NUMPY OPERATIONS ---")

print("Total Python Marks:", np.sum(python_np))

print("Average Python Marks:", np.mean(python_np))

print("Highest Python Marks:", np.max(python_np))

print("Lowest Python Marks:", np.min(python_np))

print("Standard Deviation:", np.std(python_np))


# ------------------------------------------------------------
# 6. CREATE PANDAS SERIES
# ------------------------------------------------------------

# Convert Python marks into Pandas Series

python_series = pd.Series(df['Python'])

print("\n--- PYTHON MARKS SERIES ---")
print(python_series)

# Display series information

print("\nSeries Mean:", python_series.mean())
print("Series Maximum:", python_series.max())
print("Series Minimum:", python_series.min())


# ------------------------------------------------------------
# 7. ADD NEW COLUMNS
# ------------------------------------------------------------

# Calculate total marks of three subjects

df['Total'] = (
    df['Python'] +
    df['Java'] +
    df['Database']
)

# Calculate average marks

df['Average'] = df['Total'] / 3

# Assign pass or fail based on all subject marks

df['Result'] = np.where(
    (df['Python'] >= 40) &
    (df['Java'] >= 40) &
    (df['Database'] >= 40),
    'Pass',
    'Fail'
)

print("\n--- UPDATED STUDENT DATASET ---")
print(df)


# ------------------------------------------------------------
# 8. APPLY CONDITIONS
# ------------------------------------------------------------

# Find students who scored more than 80 in Python

high_scorers = df[df['Python'] > 80]

print("\n--- STUDENTS SCORING ABOVE 80 IN PYTHON ---")
print(high_scorers[['Name', 'Python']])


# Find students having attendance above 85

good_attendance = df[df['Attendance'] > 85]

print("\n--- GOOD ATTENDANCE STUDENTS ---")
print(good_attendance[['Name', 'Attendance']])


# ------------------------------------------------------------
# 9. GROUPING EXAMPLE
# ------------------------------------------------------------

# Group students according to gender

gender_group = df.groupby('Gender')['Average'].mean()

print("\n--- AVERAGE MARKS BY GENDER ---")
print(gender_group)


# Group students according to result

result_group = df.groupby('Result')['Name'].count()

print("\n--- PASS AND FAIL COUNT ---")
print(result_group)


# ------------------------------------------------------------
# 10. SORTING DATA
# ------------------------------------------------------------

# Sort students according to average marks

sorted_students = df.sort_values(
    by='Average',
    ascending=False
)

print("\n--- STUDENTS RANKED BY AVERAGE MARKS ---")
print(sorted_students[['Name', 'Average']])


# ------------------------------------------------------------
# 11. REGEX - SEARCH FUNCTION
# ------------------------------------------------------------

text = "Avdhut is learning Python programming"

# Search for Python in the given text

pattern = r"Python"

result = re.search(pattern, text)

print("\n--- REGEX SEARCH ---")

if result:
    print("Found:", result.group())
    print("Starting Position:", result.start())
    print("Ending Position:", result.end())


# ------------------------------------------------------------
# 12. REGEX - FINDALL FUNCTION
# ------------------------------------------------------------

text = "Students scored 85, 90, 75, 95 and 88 marks"

# Extract all numbers

pattern = r"\d+"

result = re.findall(pattern, text)

print("\n--- REGEX FINDALL ---")
print(result)


# ------------------------------------------------------------
# 13. REGEX - GROUPING EXAMPLE
# ------------------------------------------------------------

text = "Admission Date: 2026-12-18"

# Capture year, month and day

pattern = r"(\d{4})-(\d{2})-(\d{2})"

result = re.search(pattern, text)

print("\n--- REGEX GROUPING ---")

if result:
    print("Complete Date:", result.group(0))
    print("Year:", result.group(1))
    print("Month:", result.group(2))
    print("Day:", result.group(3))


# ------------------------------------------------------------
# 14. REGEX - WORD BOUNDARY
# ------------------------------------------------------------

text = "Python is easy. I love Python. Python is powerful."

# Find exact word Python

pattern = r"\bPython\b"

result = re.findall(pattern, text)

print("\n--- WORD BOUNDARY ---")
print(result)


# ------------------------------------------------------------
# 15. REGEX - GREEDY MATCHING
# ------------------------------------------------------------

text = "<student>Avdhut</student><course>MCA</course>"

# Greedy matching captures the longest possible match

pattern = r"<.*>"

result = re.findall(pattern, text)

print("\n--- GREEDY MATCHING ---")
print(result)


# ------------------------------------------------------------
# 16. REGEX - NON GREEDY MATCHING
# ------------------------------------------------------------

# Non-greedy matching captures the shortest possible match

pattern = r"<.*?>"

result = re.findall(pattern, text)

print("\n--- NON GREEDY MATCHING ---")
print(result)


# ------------------------------------------------------------
# 17. REGEX - CASE INSENSITIVE
# ------------------------------------------------------------

text = "Python PYTHON python PyThOn"

# Ignore uppercase and lowercase differences

pattern = r"python"

result = re.findall(
    pattern,
    text,
    re.IGNORECASE
)

print("\n--- CASE INSENSITIVE ---")
print(result)


# ------------------------------------------------------------
# 18. REGEX - SUBSTITUTE FUNCTION
# ------------------------------------------------------------

text = "I study Java. Java is a programming language."

# Replace Java with Python

result = re.sub(
    r"Java",
    "Python",
    text
)

print("\n--- REGEX SUBSTITUTE ---")
print(result)


# ------------------------------------------------------------
# 19. REGEX - SPLIT FUNCTION
# ------------------------------------------------------------

text = "Python,Java,C++,Database,Networking"

# Split the string using comma

result = re.split(r",", text)

print("\n--- REGEX SPLIT ---")
print(result)


# ------------------------------------------------------------
# 20. REGEX - EMAIL EXTRACTION
# ------------------------------------------------------------

text = """
Contact students:
avdhut@gmail.com
rahul123@yahoo.com
priya2026@outlook.com
"""

# Extract email addresses

pattern = r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b"

result = re.findall(pattern, text)

print("\n--- EMAIL EXTRACTION ---")
print(result)


# ------------------------------------------------------------
# 21. REGEX - MOBILE NUMBER EXTRACTION
# ------------------------------------------------------------

text = "Contact numbers: 9876543210, 8765432109"

# Extract valid-looking 10-digit Indian mobile numbers

pattern = r"\b[6-9]\d{9}\b"

result = re.findall(pattern, text)

print("\n--- MOBILE NUMBER EXTRACTION ---")
print(result)


# ------------------------------------------------------------
# 22. REGEX - LOOKAHEAD
# ------------------------------------------------------------

text = "Python 85 Java 90 Database 95"

# Extract numbers followed by Java

pattern = r"\d+(?=\sJava)"

result = re.findall(pattern, text)

print("\n--- LOOKAHEAD ---")
print(result)


# ------------------------------------------------------------
# 23. REGEX - LOOKBEHIND
# ------------------------------------------------------------

text = "Python85 Java90 Database95"

# Extract numbers preceded by Java

pattern = r"(?<=Java)\d+"

result = re.findall(pattern, text)

print("\n--- LOOKBEHIND ---")
print(result)


# ------------------------------------------------------------
# 24. MATPLOTLIB - LINE GRAPH
# ------------------------------------------------------------

# Display Python marks of all students

plt.figure(figsize=(9, 5))

plt.plot(
    df['Name'],
    df['Python'],
    marker='o',
    label='Python Marks'
)

plt.title("Student Python Performance")

plt.xlabel("Student Name")
plt.ylabel("Marks")

plt.legend()
plt.grid()

plt.show()


# ------------------------------------------------------------
# 25. MATPLOTLIB - BAR GRAPH
# ------------------------------------------------------------

# Compare marks of different students

plt.figure(figsize=(10, 5))

plt.bar(
    df['Name'],
    df['Average']
)

plt.title("Student Average Marks")

plt.xlabel("Student Name")
plt.ylabel("Average Marks")

plt.xticks(rotation=45)

plt.show()


# ------------------------------------------------------------
# 26. SEABORN - SCATTER PLOT
# ------------------------------------------------------------

# Compare Python marks and Java marks

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x='Python',
    y='Java',
    hue='Gender',
    s=100
)

plt.title("Python vs Java Performance")

plt.show()


# ------------------------------------------------------------
# 27. SEABORN - HISTOGRAM
# ------------------------------------------------------------

# Display distribution of student marks

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x='Average',
    bins=5,
    kde=True
)

plt.title("Distribution of Average Marks")

plt.show()


# ------------------------------------------------------------
# 28. SEABORN - HEATMAP
# ------------------------------------------------------------

# Calculate correlation between numerical columns

correlation = df[
    ['Python', 'Java', 'Database', 'Attendance', 'Average']
].corr()

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)

plt.title("Student Performance Correlation")

plt.show()


# ------------------------------------------------------------
# 29. FINAL STUDENT REPORT
# ------------------------------------------------------------

print("\n====================================")
print("       STUDENT FINAL REPORT")
print("====================================")

print("Total Students:", len(df))

print("Class Average:", round(df['Average'].mean(), 2))

print("Highest Average:",
      df.loc[df['Average'].idxmax(), 'Name'])

print("Lowest Average:",
      df.loc[df['Average'].idxmin(), 'Name'])

print("Passed Students:", (df['Result'] == 'Pass').sum())

print("Failed Students:", (df['Result'] == 'Fail').sum())

print("\nPROGRAM EXECUTED SUCCESSFULLY!")
