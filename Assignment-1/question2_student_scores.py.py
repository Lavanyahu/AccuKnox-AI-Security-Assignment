

import requests
import json
import matplotlib.pyplot as plt

# 1. API configuration
API_URL = (
    "https://raw.githubusercontent.com/"
    "ozlerhakan/mongodb-json-files/master/"
    "datasets/students.json"
)

# 2. Fetch student data from the API
try:
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    # Dataset is stored as JSON Lines (one JSON record per line)
    students = [
        json.loads(line)
        for line in response.text.splitlines()
        if line.strip()
    ]

    print("Successfully retrieved student data.")

except requests.exceptions.RequestException as error:
    print("API request failed:", error)
    raise SystemExit(1)

except (ValueError, json.JSONDecodeError) as error:
    print("Error processing JSON data:", error)
    raise SystemExit(1)

# 3. Process student scores
student_names = []
average_scores = []

for student in students[:10]:

    name = student.get("name", "Unknown")

    scores = student.get("scores", [])

    valid_scores = [
        item["score"]
        for item in scores
        if isinstance(item.get("score"), (int, float))
    ]

    if valid_scores:
        average = sum(valid_scores) / len(valid_scores)

        student_names.append(name)
        average_scores.append(average)

# 4. Calculate overall average score
if not average_scores:
    print("No valid student scores found.")
    raise SystemExit(1)

overall_average = sum(average_scores) / len(average_scores)

print("\nStudent Average Scores:\n")

for name, score in zip(student_names, average_scores):
    print(f"{name}: {score:.2f}")

print("\nOverall Average Score:", round(overall_average, 2))

# 5. Create a bar chart
plt.figure(figsize=(12, 6))

plt.bar(student_names, average_scores)

plt.xlabel("Student Names")
plt.ylabel("Average Test Score")
plt.title("Average Test Scores of Students")

plt.xticks(rotation=45, ha="right")
plt.ylim(0, 100)

plt.tight_layout()

# 6. Save and display the chart
plt.savefig("student_scores_chart.png")

plt.show()

print("\nChart saved as student_scores_chart.png")


import requests
import json
import matplotlib.pyplot as plt

# 1. API configuration
API_URL = (
    "https://raw.githubusercontent.com/"
    "ozlerhakan/mongodb-json-files/master/"
    "datasets/students.json"
)

# 2. Fetch student data from the API
try:
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    # Dataset is stored as JSON Lines (one JSON record per line)
    students = [
        json.loads(line)
        for line in response.text.splitlines()
        if line.strip()
    ]

    print("Successfully retrieved student data.")

except requests.exceptions.RequestException as error:
    print("API request failed:", error)
    raise SystemExit(1)

except (ValueError, json.JSONDecodeError) as error:
    print("Error processing JSON data:", error)
    raise SystemExit(1)

# 3. Process student scores
student_names = []
average_scores = []

for student in students[:10]:

    name = student.get("name", "Unknown")

    scores = student.get("scores", [])

    valid_scores = [
        item["score"]
        for item in scores
        if isinstance(item.get("score"), (int, float))
    ]

    if valid_scores:
        average = sum(valid_scores) / len(valid_scores)

        student_names.append(name)
        average_scores.append(average)

# 4. Calculate overall average score
if not average_scores:
    print("No valid student scores found.")
    raise SystemExit(1)

overall_average = sum(average_scores) / len(average_scores)

print("\nStudent Average Scores:\n")

for name, score in zip(student_names, average_scores):
    print(f"{name}: {score:.2f}")

print("\nOverall Average Score:", round(overall_average, 2))

# 5. Create a bar chart
plt.figure(figsize=(12, 6))

plt.bar(student_names, average_scores)

plt.xlabel("Student Names")
plt.ylabel("Average Test Score")
plt.title("Average Test Scores of Students")

plt.xticks(rotation=45, ha="right")
plt.ylim(0, 100)

plt.tight_layout()

# 6. Save and display the chart
plt.savefig("student_scores_chart.png")

plt.show()

print("\nChart saved as student_scores_chart.png")
