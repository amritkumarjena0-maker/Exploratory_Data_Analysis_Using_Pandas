import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = {
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Ravi", "Anjali", "Karan", "Pooja", "Vikas", "Neha"],
    "Age": [20, 21, 19, 20, 22, 21, 20, 19, 22, 20],
    "Gender": ["Male", "Male", "Female", "Female", "Male", "Female", "Male", "Female", "Male", "Female"],
    "Math": [85, 76, 92, 88, 65, 95, 72, 89, 78, 91],
    "Science": [80, 75, 95, 85, 70, 92, 68, 90, 76, 94],
    "English": [78, 82, 90, 86, 72, 94, 75, 88, 80, 96]
}

df = pd.DataFrame(data)

print("\n========== STUDENT DATASET ==========")
print(df)

print("\n========== DATASET INFORMATION ==========")
print(df.info())

print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())

df["Average"] = df[["Math", "Science", "English"]].mean(axis=1)

print("\n========== TOP PERFORMING STUDENT ==========")
top_student = df.loc[df["Average"].idxmax()]
print(top_student)

print("\n========== SUBJECT-WISE AVERAGE ==========")
print(df[["Math", "Science", "English"]].mean())

print("\n========== GENDER DISTRIBUTION ==========")
print(df["Gender"].value_counts())

print("\n========== CORRELATION ANALYSIS ==========")
print(df[["Math", "Science", "English", "Average"]].corr())

plt.figure(figsize=(8, 5))
plt.bar(df["Name"], df["Average"])
plt.title("Student Average Performance")
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

df[["Math", "Science", "English"]].mean().plot(
    kind="bar", color=["blue", "green", "orange"]
)
plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.show()

df.to_csv("eda_result.csv", index=False)

print("\nEDA COMPLETED SUCCESSFULLY!")
print("Analyzed data saved to eda_result.csv")
