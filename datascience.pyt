import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
students={
    "Name":["Arun","Kiran","Sita","Raj","Priya","Rahul","Anu","Ravi"],
    "Department":["CSE","IT","CSE","IT","CSE","ECE","ECE","CSE"],
    "Marks":[75,88,95,60,92,55,78,85],
    "Attendance":[85,90,95,70,92,65,80,88]    
}
df=pd.DataFrame(students)
department_avg=df.groupby("Department")["Marks"].mean()
department_count=df["Department"].value_counts()
fig,ax=plt.subplots(2,2)
ax[0,0].bar(department_avg.index,department_avg.values)
ax[0,0].set_title("Department-wise Average Marks")
ax[0,0].set_xlabel("Department")
ax[0,0].set_ylabel("Average Marks")
ax[0,1].scatter(df["Attendance"],df["Marks"])
ax[0,1].set_title("Attendance vs Marks")
ax[0,1].set_xlabel("Attendance")
ax[0,1].set_ylabel("Marks")
ax[1,0].pie(department_count.values,labels=department_count.index,autopct="%1.1f%%")
ax[1,0].set_title("Department Distribution Pie chart")
ax[1,1].hist(df["Marks"],bins=5)
ax[1,1].set_title("Student Marks Distribution")
ax[1,1].set_xlabel("Marks")
ax[1,1].set_ylabel("Number of Students")
plt.tight_layout()
plt.show()