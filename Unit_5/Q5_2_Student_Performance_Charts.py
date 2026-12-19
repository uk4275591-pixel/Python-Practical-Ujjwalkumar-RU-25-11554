# Name: Ujjwal Kumar
# Roll Number: RU-25-11554
# Unit: 5 | Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

students = []
for i in range(1, 21):
    marks = [50 + (i * 3) % 51, 45 + (i * 5) % 56,
             40 + (i * 7) % 61, 48 + (i * 4) % 53,
             42 + (i * 6) % 59]
    students.append([f"Student {i}"] + marks)

df = pd.DataFrame(students, columns=["Name", "Python", "Java", "Maths", "English", "DBMS"])
subjects = ["Python", "Java", "Maths", "English", "DBMS"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    if p >= 80: return "A"
    if p >= 70: return "B"
    if p >= 60: return "C"
    if p >= 50: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
print("Subject averages:\n", averages)
print("\nGrade distribution:\n", df["Grade"].value_counts())
print("\nStudent report:\n", df)

plt.figure(figsize=(9, 5))
bars = plt.bar(subjects, averages)
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.ylabel("Average marks")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("average_marks.png", dpi=300)
plt.close()

counts = df["Grade"].value_counts()
plt.figure(figsize=(7, 7))
plt.pie(counts, labels=counts.index, autopct="%1.1f%%",
        explode=[0.1] + [0] * (len(counts) - 1), startangle=90)
plt.title("Grade Distribution")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black")
plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_performance.csv", index=False)
print("Saved three chart PNG files and student_performance.csv")
