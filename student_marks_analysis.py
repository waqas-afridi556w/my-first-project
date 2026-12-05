# Project: Why are students weak in Mathematics?
# By: Waqas Afridi - Jamrud, District Khyber
# Pilot analysis of 10 students to help schools in Khyber Pakhtunkhwa
#
# Note: Students below 50 are treated as 'struggling' -
# above the 33-mark KPK pass line, but below a level
# where maths foundations are secure.

# Marks of 10 students in 3 subjects (out of 100)
students = ["Ahmad", "Ayesha", "Bilal", "Fatima", "Hassan",
            "Iqra", "Kamran", "Maryam", "Usman", "Zainab"]

math_marks = [45, 78, 38, 65, 52, 88, 41, 70, 35, 60]
english_marks = [60, 82, 55, 70, 65, 90, 58, 75, 50, 68]
science_marks = [58, 80, 50, 68, 60, 92, 55, 72, 48, 65]

def average(marks):
    return sum(marks) / len(marks) if marks else 0

# Calculate averages once and store them
avg_math = average(math_marks)
avg_eng = average(english_marks)
avg_sci = average(science_marks)

print("=== Analysis of 10 Students ===")
print(f"Average in Mathematics: {avg_math:.1f} (Min: {min(math_marks)}, Max: {max(math_marks)})")
print(f"Average in English: {avg_eng:.1f} (Min: {min(english_marks)}, Max: {max(english_marks)})")
print(f"Average in Science: {avg_sci:.1f} (Min: {min(science_marks)}, Max: {max(science_marks)})")
print()

# Find lowest subject from stored averages
averages = {"Mathematics": avg_math, "English": avg_eng, "Science": avg_sci}
lowest = min(averages, key=averages.get)
print(f"Lowest average subject: {lowest}")
print()

print("=== Students Weak in Mathematics (Below 50) ===")
weak_count = 0
for name, mark in zip(students, math_marks):
    if mark < 50:
        print(f"{name}: {mark} marks - NEEDS HELP")
        weak_count += 1

print()
print(f"Result: {weak_count} out of {len(students)} students are weak in Mathematics")
print()

# KEY FINDING: How many students have Maths as lowest?
math_lowest = 0
for name, m, e, s in zip(students, math_marks, english_marks, science_marks):
    if m < e and m < s:
        math_lowest += 1

# GAP ANALYSIS: Math vs average of other subjects
weak_gap = []
strong_gap = []
for m, e, s in zip(math_marks, english_marks, science_marks):
    gap = m - (e + s) / 2
    if m < 50:
        weak_gap.append(gap)
    else:
        strong_gap.append(gap)

print(f"Maths is the lowest subject for {math_lowest} out of {len(students)} students")
print(f"Average maths gap - weak students: {average(weak_gap):+.1f} points")
print(f"Average maths gap - strong students: {average(strong_gap):+.1f} points")
print()

# BANDED GAP: Shows gradient, not just weak vs strong
# This catches borderline students like Hassan (52, gap -10.5)
print("Gap by performance band:")
for lo, hi, label in [(0, 50, "Below 50"), (50, 65, "50-64"), (65, 101, "65+")]:
    band = [m - (e + s) / 2
            for m, e, s in zip(math_marks, english_marks, science_marks)
            if lo <= m < hi]
    if band:
        print(f"  {label:8}: {average(band):+.1f} points ({len(band)} students)")

print()
print("Finding: Maths is every student's weakest subject, but the gap is")
print("much larger for struggling students. This points to a systemic")
print("maths-teaching weakness that widens inequality between students.")
print()
print(f"NOTE: Small sample of {len(students)} students - results are indicative, not conclusive.")
print("Conclusion: Schools need data to track students and give extra help in Maths.")
