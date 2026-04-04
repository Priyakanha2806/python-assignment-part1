# ================================
# Task 1 — Data Parsing & Cleaning
# ================================

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for student in raw_students:
    name = student["name"].strip().title()
    roll = int(student["roll"])
    marks = list(map(int, student["marks_str"].split(", ")))

    # Validate name
    is_valid = all(word.isalpha() for word in name.split())
    print(f"{name}: {'✓ Valid name' if is_valid else '✗ Invalid name'}")

    # Store cleaned data
    cleaned_students.append({"name": name, "roll": roll, "marks": marks})

    # Print profile
    print("="*32)
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("="*32)

# Roll 103 special case
for s in cleaned_students:
    if s["roll"] == 103:
        print(s["name"].upper())
        print(s["name"].lower())


# =====================================
# Task 2 — Marks Analysis
# =====================================

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

def get_grade(m):
    if m >= 90: return "A+"
    elif m >= 80: return "A"
    elif m >= 70: return "B"
    elif m >= 60: return "C"
    else: return "F"

for sub, m in zip(subjects, marks):
    print(f"{sub}: {m} ({get_grade(m)})")

total = sum(marks)
avg = round(total / len(marks), 2)

print("Total:", total)
print("Average:", avg)

max_mark = max(marks)
min_mark = min(marks)

print("Highest:", subjects[marks.index(max_mark)], max_mark)
print("Lowest:", subjects[marks.index(min_mark)], min_mark)

# While loop input
new_count = 0

while True:
    sub = input("Enter subject (or 'done'): ")
    if sub.lower() == "done":
        break

    try:
        m = int(input("Enter marks (0–100): "))
        if 0 <= m <= 100:
            subjects.append(sub)
            marks.append(m)
            new_count += 1
        else:
            print("Invalid marks range!")
    except:
        print("Invalid input!")

print("New subjects added:", new_count)
print("Updated average:", round(sum(marks)/len(marks), 2))


# =====================================
# Task 3 — Class Summary
# =====================================

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("\nName              | Average | Status")
print("----------------------------------------")

averages = []

for name, m in class_data:
    avg = round(sum(m)/len(m), 2)
    status = "Pass" if avg >= 60 else "Fail"
    averages.append(avg)
    print(f"{name:<18} | {avg:>6} | {status}")

print("\nPassed:", sum(1 for a in averages if a >= 60))
print("Failed:", sum(1 for a in averages if a < 60))

topper = max(class_data, key=lambda x: sum(x[1])/len(x[1]))
top_avg = round(sum(topper[1])/len(topper[1]), 2)

print("Topper:", topper[0], top_avg)
print("Class Average:", round(sum(averages)/len(averages), 2))


# =====================================
# Task 4 — String Manipulation
# =====================================

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

clean_essay = essay.strip()

print("\nTitle Case:\n", clean_essay.title())

print("\nCount of 'python':", clean_essay.count("python"))

print("\nReplaced:\n", clean_essay.replace("python", "Python 🐍"))

sentences = clean_essay.split(". ")
print("\nSentence List:", sentences)

print("\nNumbered Sentences:")
for i, s in enumerate(sentences, 1):
    if not s.endswith("."):
        s += "."
    print(f"{i}. {s}")