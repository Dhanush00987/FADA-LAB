nan = float("nan")

rows = [
    {"Name": "dhanush", "Marks": 85, "Age": 20},
    {"Name": "chandu", "Marks": 70, "Age": 21},
    {"Name": "Ram", "Marks": nan, "Age": 22},
    {"Name": "Shiva", "Marks": 85, "Age": 20},
]

def is_nan(v):
    return isinstance(v, float) and v != v

print("Head:")
for r in rows[:5]:
    print(r)

# Drop exact duplicates (treating NaN == NaN)
deduped = []
for r in rows:
    is_dup = False
    for existing in deduped:
        if (
            existing["Name"] == r["Name"]
            and existing["Age"] == r["Age"]
            and (
                existing["Marks"] == r["Marks"]
                or (is_nan(existing["Marks"]) and is_nan(r["Marks"]))
            )
        ):
            is_dup = True
            break
    if not is_dup:
        deduped.append(dict(r))

# Fill missing Marks with mean of non-NaN Marks
valid_marks = [r["Marks"] for r in deduped if not is_nan(r["Marks"])]
mean_marks = sum(valid_marks) / len(valid_marks)
for r in deduped:
    if is_nan(r["Marks"]):
        r["Marks"] = mean_marks

print("\nSorted by Marks:")
for r in sorted(deduped, key=lambda x: x["Marks"]):
    print(r)

print("\nMean Marks by Age:")
groups = {}
for r in deduped:
    groups.setdefault(r["Age"], []).append(r["Marks"])
for age in sorted(groups):
    vals = groups[age]
    print(f"Age {age}: {sum(vals) / len(vals)}")

a = [10, 20, 30]
print("\nArray * 2:")
print([x * 2 for x in a])

print("\nLoop * 2:")
for x in a:
    print(int(x * 2))