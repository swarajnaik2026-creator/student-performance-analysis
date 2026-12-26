import pandas as pd

# Load the student dataset
df = pd.read_csv("data/student_data.csv")

subjects = ["Maths", "Science", "English"]

# Calculate total and average marks
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)

# Assign grades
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

df["Grade"] = df["Average"].apply(calculate_grade)

# Display student performance
print(df)

# Subject-wise average
print("\nSubject-wise average:")
# Display highest average score
print("\nHighest Average Score:", df["Average"].max())
print(df[subjects].mean())

# Find topper
print("\nTopper:")
print(df.loc[df["Total"].idxmax()])
