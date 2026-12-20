
# Name: Riya Rani
# Roll No: RU-25-11190
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Aman", "Riya", "Rahul", "Priya", "Neha",
             "Raj", "Simran", "Karan", "Anjali", "Vikas",
             "Pooja", "Arjun", "Meena", "Rohit", "Sana",
             "Deepak", "Isha", "Mohit", "Kavya", "Varun"],

    "Python": [85, 92, 65, 45, 78, 88, 55, 72, 95, 60,
               80, 70, 90, 50, 82, 68, 75, 87, 93, 62],

    "Java": [80, 95, 70, 50, 75, 85, 60, 78, 90, 65,
             82, 72, 88, 55, 80, 70, 77, 85, 91, 68],

    "DBMS": [90, 88, 75, 40, 80, 92, 65, 70, 96, 62,
             85, 73, 89, 58, 84, 72, 79, 90, 94, 66],

    "Maths": [75, 90, 68, 45, 82, 87, 58, 74, 93, 65,
              80, 70, 85, 52, 78, 69, 76, 88, 92, 60],

    "English": [88, 85, 72, 55, 79, 90, 62, 80, 95, 68,
                83, 75, 87, 60, 85, 73, 81, 89, 96, 70]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "DBMS", "Maths", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)

print(df)
print("\nSubject Averages:")
print(df[subjects].mean())

# 1. Bar Chart
averages = df[subjects].mean()

averages.plot(kind="bar", title="Average Marks per Subject")
plt.ylabel("Average Marks")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# 2. Pie Chart
grade_count = df["Grade"].value_counts()

plt.figure()
plt.pie(grade_count, labels=grade_count.index,
        autopct="%1.1f%%", explode=[0.1] +
        [0] * (len(grade_count) - 1))
plt.title("Grade Distribution")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# 3. Histogram
plt.figure()
plt.hist(df["Percentage"], bins=5, edgecolor="black")
plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid()
plt.savefig("histogram.png", dpi=300)
plt.show()

print("All three charts saved successfully")
