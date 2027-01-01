from pathlib import Path
import json
import grader

cases_path = Path("cases.json")
cases = json.loads(cases_path.read_text(encoding="utf-8"))
mismatches = []

count = 0
for index, case in enumerate(cases):
    is_correct = grader.grade(case["question"], case["answer"])
    if case["expected"] == is_correct:
        count += 1   
    else:
        mismatches.append(case)

print(f"Model accuracy: {(count / (index + 1)):.0%}")
print("Mismatches:")
for mismatch in mismatches:
    print(mismatch["question"], "->", mismatch["answer"])
