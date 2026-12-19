# Name: Komal Sahu
# Erp: RU-25-10691
# Unit: 5
# Question No: 5.2

import pandas as pd
import matplotlib.pyplot as plt

# Create student dataset
data = {
    "Name": ["Aman", "Riya", "Rahul", "Neha", "Priya"],
    "Marks": [85, 90, 65, 78, 95]
}

df = pd.DataFrame(data)

print("Student Performance Report")
print(df)

# Calculate average marks
average = df["Marks"].mean()
print("\nAverage Marks:", average)

# Bar Chart
plt.figure(figsize=(7, 5))
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks - Bar Chart")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.show()

# Pie Chart
plt.figure(figsize=(6, 6))
plt.pie(df["Marks"], labels=df["Name"], autopct="%1.1f%%")
plt.title("Student Marks - Pie Chart")
plt.show()

# Histogram
plt.figure(figsize=(7, 5))
plt.hist(df["Marks"], bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.show()

# Save report
df.to_csv("student_report.csv", index=False)

print("\nStudent report saved successfully!")