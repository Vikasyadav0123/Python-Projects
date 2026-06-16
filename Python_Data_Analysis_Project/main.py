import pandas as pd
import matplotlib.pyplot as plt 

data = pd.read_csv("student_data.csv") 

print("\n===== BASIC ANALYSIS =====")
print(data)


average_marks = data["Marks"].mean() 
maximum_marks = data["Marks"].max() 
minimum_marks = data["Marks"].min()

print("Average Marks:", average_marks)
print("Maximum Marks:", maximum_marks)
print("Minimum Marks:", minimum_marks)

plt.figure(figsize=(8,5))
plt.bar(data["Name"], data["Marks"])

plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")


plt.savefig("bar_chart.png")
plt.show()



plt.figure(figsize=(8,5))
plt.scatter(data["StudyHours"], data["Marks"])

plt.table("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.savefig("scatter_plot.png")
plt.show()


correlation = data[["StudyHours", "Marks", "Attendance"]].corr()

plt.figure(figsize=(6,5))
plt.imshow(correlation)

plt.colorbar()

plt.xticks(range(len(correlation.columns)), correlation.columns)
plt.yticks(range(len(correlation.columns)), correlation.columns)

plt.title("Heatmap of correlation")
for i in range(len(correlation.columns)):
    for j in range(len(correlation.columns)):
      plt.text(j, i, round(correlation.iloc[i, j], 2), 
                     ha='center',
                      va='center')

plt.savefig("heatmap.png")      
plt.show()     



print("\n===== INSIGHTS =====")

print("1. Average Marks =", round(average_marks, 2))
print("2. Students who study more generally score higher marks.")
print("3. Attendance has a positive relationship with marks.")
print("4. Heatmap shows the correlation among study hours, marks and attendance.")
      