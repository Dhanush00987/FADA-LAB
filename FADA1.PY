import csv
import json
import urllib.request

data = [
    ["ID", "Name", "Python", "Java", "Maths"],
    [1, "dhanush", 85, 90, 88],
    [2, "ram", 70, 75, 80],
    [3, "Ravi", 55, 65, 60]
]

with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(data)

url = "https://jsonplaceholder.typicode.com/users"
with urllib.request.urlopen(url) as response:
    users = json.loads(response.read().decode())

result = []

with open("students.csv", "r") as f:
    for r in csv.DictReader(f):
        total = int(r["Python"]) + int(r["Java"]) + int(r["Maths"])
        result.append({
            "Name": r["Name"],
            "Total": total,
            "Grade": "A" if total >= 250 else "B" if total >= 200 else "C" if total >= 150 else "D",
            "Email": users[int(r["ID"]) - 1]["email"]
        })

with open("result.json", "w") as f:
    json.dump(result, f, indent=4)

print(result)