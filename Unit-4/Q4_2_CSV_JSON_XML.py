
# Name: Riya Rani
# Roll No: RU-25-11190
# Unit: 4
# Question: 4.2

import csv
import json
import xml.etree.ElementTree as ET

records = [
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Riya", "CSE", 92, "Pass"],
    [3, "Rahul", "IT", 65, "Pass"],
    [4, "Priya", "IT", 45, "Fail"],
    [5, "Neha", "CSE", 78, "Pass"],
    [6, "Raj", "IT", 88, "Pass"],
    [7, "Simran", "CSE", 55, "Pass"],
    [8, "Karan", "IT", 72, "Pass"],
    [9, "Anjali", "CSE", 95, "Pass"],
    [10, "Vikas", "IT", 60, "Pass"]
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(records)

with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    data = list(reader)

scores = [int(r["Score"]) for r in data]

print("Count:", len(scores))
print("Mean:", sum(scores) / len(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))

cleaned = [r for r in data if int(r["Score"]) >= 60]

with open("students.json", "w") as f:
    json.dump(cleaned, f, indent=4)

root = ET.Element("Students")

for r in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in r.items():
        ET.SubElement(student, key).text = value

ET.ElementTree(root).write("students.xml")

html = "<html><body><h2>Student Report</h2><table border='1'>"

html += "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th></tr>"

for r in cleaned:
    html += "<tr>" + "".join(
        f"<td>{r[k]}</td>" for k in ["ID", "Name", "Branch", "Score"]
    ) + "</tr>"

html += "</table></body></html>"

with open("students.html", "w") as f:
    f.write(html)

print("CSV, JSON, XML and HTML files created")

