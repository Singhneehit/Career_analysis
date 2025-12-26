import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("career_survey.csv")

# Display basic info
print("First 5 rows:\n", df.head())
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing values:\n", df.isnull().sum())

# Descriptive statistics
print("\nCareer Preference Count:")
print(df["Career_Preference"].value_counts())

print("\nCareer Preference Percentage:")
print(df["Career_Preference"].value_counts(normalize=True) * 100)

# Bar chart
plt.figure(figsize=(8,5))
df["Career_Preference"].value_counts().plot(kind="bar")
plt.title("Career Preference Distribution")
plt.xlabel("Career Option")
plt.ylabel("Number of Students")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Pie chart
plt.figure(figsize=(6,6))
df["Career_Preference"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.title("Career Preference Percentage")
plt.ylabel("")
plt.show()

# Branch vs Career
plt.figure(figsize=(10,6))
sns.countplot(data=df, x="Branch", hue="Career_Preference")
plt.title("Branch-wise Career Preference")
plt.tight_layout()
plt.show()
