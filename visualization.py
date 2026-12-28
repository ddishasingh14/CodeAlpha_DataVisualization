
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("student-mat.csv", sep=";")

# Gender-wise Average Performance
plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="sex", y="G3", estimator="mean")

plt.title("Average Final Grades by Gender")
plt.xlabel("Gender (F = Female, M = Male)")
plt.ylabel("Average Final Grade")

plt.savefig("gender_performance.png")

plt.show()

# Graph 2: Age Distribution

plt.figure(figsize=(8, 5))

sns.histplot(data=df, x="age", bins=10, kde=True)

plt.title("Age Distribution of Students")
plt.xlabel("Age")
plt.ylabel("Number of Students")

plt.savefig("age_distribution.png")

plt.show()

# Graph 3: Past Failures vs Final Grades

plt.figure(figsize=(8, 5))

sns.barplot(data=df, x="failures", y="G3", estimator="mean")

plt.title("Past Failures vs Average Final Grades")
plt.xlabel("Number of Past Failures")
plt.ylabel("Average Final Grade")

plt.savefig("failures_vs_grades.png")

plt.show()

# Graph 4: Absences vs Final Grades

plt.figure(figsize=(8, 5))

sns.scatterplot(data=df, x="absences", y="G3")

plt.title("Absences vs Final Grades")
plt.xlabel("Number of Absences")
plt.ylabel("Final Grade (G3)")

plt.savefig("absences_vs_grades.png")

plt.show()



