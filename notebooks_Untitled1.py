import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("studentPerformance0.csv")
df.head()
df.tail()
df.info()
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
df.columns
df.describe()
df.isnull().sum()
df.duplicated().sum()
df.dtypes
correlation = df.corr(numeric_only=True)

print(correlation)
plt.figure(figsize=(6,4))
plt.hist(df["FinalScore"])
plt.title("Distribution of Final Scores")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.show()
df["Gender"].value_counts().plot(kind="bar")

plt.title("Gender Distribution")

plt.show()
df["ExtraActivities"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Participation in Extracurricular Activities")

plt.show()
plt.boxplot(df["FinalScore"])

plt.title("Final Score Box Plot")

plt.show()
plt.scatter(df["StudyTime"], df["FinalScore"])

plt.xlabel("Study Time")

plt.ylabel("Final Score")

plt.title("Study Time vs Final Score")

plt.show()
plt.plot(df["PreviousMarks"])

plt.title("Previous Marks")

plt.show()









