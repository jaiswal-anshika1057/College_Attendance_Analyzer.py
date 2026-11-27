import pandas as pd
import matplotlib.pyplot as plt 
# College Attenddance Analyzer 
# Real World Python Project 
data = {
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Student_Name": ["Anshika", "Ansh", "Suryayash", "Shoaib", "Nnadani", "Neha", "Ayush", "Aray", "vinay", "Vikas"],
    "Total_classes": [50, 50, 50, 50, 50, 50, 50, 50, 50, 50],
    "Present_classes": [45, 38, 48, 30, 42, 25, 47, 35, 40, 20] 
}
df = pd.DataFrame(data)
# Calculate Attendance Percentage 
df["Attendance_Percentage"] = (df["Present_classes"] / df["Total_classes"]) * 100
# Calculate Absent Classes
df["Absent_Classes"] = (df["Total_classes"] - df["Present_classes"])
# Attendance Status
df["Status"] = df["Attendance_Percentage"].apply (lambda x: "Eligible" if x >= 75 else "Short Attendance")
# Display Student Data 
print("\n========== COLLEGE ATTENDNCE ANALYZER ==========")
print("\nComplete Student Attendance Report:")
print(df.to_string(index=False))
# Total Students 
print("\nTotal Student :", len(df))
# Average Attendance
print("Average Attenddance:", round (df["Attendance_Percentage"].mean(), 2),"%")
# Highest Attendance 
print("\nHighest Attendance:")
print(df.loc[df["Attendance_Percentage"].idxmax(), ["Student_Name", "Attendance_Percentage"]])
# Lowest Attendance 
print("\nLowest Attendance:")
print(df.loc[df["Attendance_Percentage"].idxmin(), ["Student_Name", "Attendance_Percentage"]])
# Students Below 75%
short_attendance = df[df["Attendance_Percentage"] < 75]
print("\nStudents Below 75% Attendance:")
print(short_attendance[["Student_Name", "Attendance_Percentage"]].to_string(index=False))
# Save Report
df.to_csv("college_attendance_report.csv", index=False)
print("\nAttendance Report Saved Successfully!")
# Bar chart 
plt.figure(figsize=(10, 5))
plt.bar(df["Student_Name"],
df["Attendance_Percentage"])
plt.axhline(y=75, linestyle="--", label="75% Attendance")
plt.title("College Student Attendance Analysis")
plt.xlabel("Student Name")
plt.ylabel("Attendance Percentage")
plt.legend()
plt.tight_layout()
plt.show()
# pie chart 
eligible = len(df[df["Attendance_Percentage"] >= 75])
not_eligible = len(df[df["Attendance_Percentage"] <75])
plt.figure(figsize=(6, 6))
plt.pie([eligible, not_eligible], labels=["Eligible", "Below75%"], autopct="%1.1f%%", startangle=90)
plt.title("Student Attendance Eligility")
plt.show()