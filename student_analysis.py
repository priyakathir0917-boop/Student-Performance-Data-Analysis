import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#Create student dataset

data = pd.read_csv("students.csv")

print("STUDENT PERFORMANCE ANALYSIS")
print("----------------------------")

#Calculate average marks

subjects = ["Maths", "Science", "English"]
data["Average"] = data[subjects].mean(axis=1)

#Calculate grades

# Calculate grades
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

data["Grade"] = data["Average"].apply(calculate_grade)
#Display results

print("\nStudent Results:")
print(data.to_string(index=False))

#Class average

class_average = np.mean(data["Average"])
print("\nClass Average:", round(class_average, 2))

#Topper

topper = data.loc[data["Average"].idxmax()]
print("\nTopper:", topper["Name"])

#Missing values

print("\nMissing Values:")
print(data.isnull().sum())

#Bar chart

plt.figure(figsize=(10, 5))
plt.bar(data["Name"], data["Average"])
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.title("Student Performance Analysis")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("student_performance.png")
plt.show()

#Save results

data.to_csv("student_results.csv", index=False)

print("\nAnalysis Completed Successfully!")