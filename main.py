import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# Load dataset
df = pd.read_csv("productivity.csv")

# Features and target
X = df[[
    "Study",
    "SocialMedia",
    "Sleep",
    "Attendance",
    "Assignments"
]]

y = df["Productivity"]

# Train model
model = RandomForestRegressor(random_state=42)
model.fit(X, y)

print("\n========== Productivity DNA Analyzer ==========\n")

# User inputs
study = float(input("Study Hours per Day: "))
social = float(input("Social Media Hours per Day: "))
sleep = float(input("Sleep Hours per Day: "))
attendance = float(input("Attendance Percentage: "))
assignments = int(input("Assignments Completed: "))

# Predict productivity score
result = model.predict([[
    study,
    social,
    sleep,
    attendance,
    assignments
]])

score = result[0]

# DNA Profile Classification
if score >= 85:
    profile = "Elite Performer"
elif score >= 70:
    profile = "Focused Learner"
elif score >= 50:
    profile = "Average Worker"
else:
    profile = "Chronic Procrastinator"

# Analysis for productivity killer
factors = {
    "Low Study Hours": max(0, 5 - study),
    "High Social Media Usage": social,
    "Low Sleep": max(0, 7 - sleep),
    "Low Attendance": max(0, 75 - attendance),
    "Incomplete Assignments": max(0, 10 - assignments)
}

killer = max(factors, key=factors.get)

# Output
print("\n========== Analysis Report ==========\n")

print(f"Predicted Productivity Score: {score:.2f}%")
print(f"DNA Profile: {profile}")
print(f"Biggest Productivity Killer: {killer}")

print("\nSuggestions:")

if study < 4:
    print("✓ Increase study time.")

if social > 4:
    print("✓ Reduce social media usage.")

if sleep < 7:
    print("✓ Improve sleep schedule.")

if attendance < 75:
    print("✓ Attend classes more regularly.")

if assignments < 8:
    print("✓ Complete assignments on time.")

print("\n=====================================")