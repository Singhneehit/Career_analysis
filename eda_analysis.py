import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("career_survey.csv")

print(df.head())
print(df.info())

# Career preference count
print(df["Career_Preference"].value_counts())

# Bar plot
plt.figure(figsize=(8,5))
df["Career_Preference"].value_counts().plot(kind="bar")
plt.title("Career Preference Distribution")
plt.xlabel("Career")
plt.ylabel("Number of Students")
plt.show()
