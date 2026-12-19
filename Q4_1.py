# Name: Komal Sahu
# Erp: RU-25-10691
# Unit: 4
# Question No: 4.1

from collections import Counter
import re

# Sample log data
log_data = """
INFO: Application started
ERROR: File not found
WARNING: Low memory
INFO: User logged in
ERROR: Database connection failed
INFO: Data loaded successfully
WARNING: Disk space low
ERROR: Network problem
INFO: Application running
INFO: User logged out
"""

# Save log data
with open("log.txt", "w") as file:
    file.write(log_data)

# Read log file
with open("log.txt", "r") as file:
    lines = file.readlines()

# Count log levels
info_count = 0
error_count = 0
warning_count = 0

for line in lines:
    if "INFO" in line:
        info_count += 1
    elif "ERROR" in line:
        error_count += 1
    elif "WARNING" in line:
        warning_count += 1

# Word analysis
words = re.findall(r'\b\w+\b', log_data.lower())
word_count = Counter(words)

print("--- LOG ANALYSIS REPORT ---")
print("Total Lines:", len(lines))
print("INFO Count:", info_count)
print("ERROR Count:", error_count)
print("WARNING Count:", warning_count)

print("\nTop 5 Words:")
for word, count in word_count.most_common(5):
    print(word, ":", count)

# Save report
with open("audit_report.txt", "w") as file:
    file.write("LOG ANALYSIS REPORT\n")
    file.write(f"Total Lines: {len(lines)}\n")
    file.write(f"INFO: {info_count}\n")
    file.write(f"ERROR: {error_count}\n")
    file.write(f"WARNING: {warning_count}\n")

print("\nReport saved successfully!")