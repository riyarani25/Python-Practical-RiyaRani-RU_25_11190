
# Name: Riya Rani
# Roll No: RU-25-11190
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime

logs = [
    "INFO Server started",
    "WARNING Memory usage high",
    "ERROR Database failed",
    "INFO User logged in",
    "INFO File uploaded"
] * 4

with open("server.log", "w") as f:
    for i, log in enumerate(logs):
        f.write(f"{datetime.now()} {log}\n")

with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.split()

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1

common = Counter(words).most_common(5)

report = f"""
LOG ANALYSIS REPORT
Total Lines: {len(lines)}
Total Words: {len(words)}
Total Characters: {len(data)}

Severity Count:
{severity}

Top 5 Words:
{common}
"""

with open("report.txt", "w") as f:
    f.write(report)

with open("audit.txt", "a") as f:
    f.write("Executed at: " + str(datetime.now()) + "\n")

print(report)
print("Files generated successfully")
