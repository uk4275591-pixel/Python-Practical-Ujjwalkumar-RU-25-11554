# Name: Ujjwal Kumar
# Roll Number: RU-25-11554
# Unit: 4 | Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from statistics import mean

records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aman", "CSE", 88, "Pass"], [2, "Neha", "ECE", 76, "Pass"],
    [3, "Ravi", "CSE", 91, "Pass"], [4, "Priya", "IT", 67, "Pass"],
    [5, "Karan", "ECE", 54, "Pass"], [6, "Isha", "IT", 82, "Pass"],
    [7, "Arjun", "CSE", 43, "Fail"], [8, "Meera", "ECE", 95, "Pass"],
    [9, "Dev", "IT", 72, "Pass"], [10, "Sara", "CSE", 61, "Pass"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(records)

with open("students.csv", newline="") as file:
    data = list(csv.DictReader(file))

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = int(row["Score"])

groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("Branch statistics:")
for branch, scores in groups.items():
    print(branch, "mean:", round(mean(scores), 2),
          "min:", min(scores), "max:", max(scores), "count:", len(scores))

passed = [row for row in data if row["Score"] >= 60]
with open("students.json", "w") as file:
    json.dump(passed, file, indent=4)

root = ET.Element("Students")
for row in passed:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "".join(
    f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
    for r in passed
)
with open("students.html", "w") as file:
    file.write("<html><body><h2>Student Report</h2><table border='1'>"
               "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"
               + html_rows + "</table></body></html>")

print("Exported students.json, students.xml and students.html")
