subjects = ["Math", "Physics", "English"]
scores = []

for subject in subjects:
    score = float(input(f"Enter the {subject} score: "))
    scores.append(score)

average = sum(scores) / len(scores)

if average >= 90:
    level = "Excellent"
elif average >= 60:
    level = "Pass"
else:
    level = "Needs improvement"

print(f"Average score: {average:.1f}")
print("Result:", level)
