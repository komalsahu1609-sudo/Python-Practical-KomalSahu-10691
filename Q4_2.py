# Name: Komal Sahu
# Erp: RU-25-10691
# Unit: 4
# Question No: 4.2

import csv
import json
import xml.etree.ElementTree as ET
import statistics

# Sample CSV Data (10 Records)
data = [
    ["ID", "Name", "Marks"],
    [1, "Aman", 85],
    [2, "Riya", 90],
    [3, "Rahul", 65],
    [4, "Neha", 78],
    [5, "Priya", 95],
    [6, "Karan", 55],
    [7, "Ankit", 88],
    [8, "Sneha", 72],
    [9, "Rohit", 60],
    [10, "Pooja", 92]
]

# Create CSV File
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

# Read CSV File
students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Marks"] = int(row["Marks"])
        students.append(row)

# Convert CSV to JSON
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

# Convert CSV to XML
root = ET.Element("Students")

for student in students:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        ET.SubElement(student_element, key).text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8",
           xml_declaration=True)

# Statistical Analysis
marks = [student["Marks"] for student in students]

average = statistics.mean(marks)
highest = max(marks)
lowest = min(marks)

# Threshold Analysis
threshold = 75
passed = [s for s in students if s["Marks"] >= threshold]

# Create HTML Report
html = """
<html>
<head>
<title>Student Report</title>
</head>
<body>
<h1>Student Marks Report</h1>
<table border="1">
<tr><th>ID</th><th>Name</th><th>Marks</th></tr>
"""

for student in students:
    html += f"<tr><td>{student['ID']}</td>"
    html += f"<td>{student['Name']}</td>"
    html += f"<td>{student['Marks']}</td></tr>"

html += """
</table>
</body>
</html>
"""

with open("students.html", "w") as file:
    file.write(html)

# Display Results
print("--- STUDENT DATA ANALYSIS ---")
print("Total Students:", len(students))
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)

print("\nStudents scoring 75 or above:")

for student in passed:
    print(student["Name"], student["Marks"])

print("\nCSV, JSON, XML and HTML files created successfully!")