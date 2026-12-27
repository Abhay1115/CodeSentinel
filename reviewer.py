import json
import sys

file_path = "samples/example.py"
if not file_path.endswith(".py"):
    print("Error: Only Python(.py) files are supported!")
    sys.exit(1)

try:
    with open(file_path, "r", encoding="utf-8") as file:
        source_code = file.read()

except FileNotFoundError:
    print(f"Error:File '{file_path}' not found.")
    sys.exit(1)
if not source_code.strip():
    print("Error: Python file is empty.")
    sys.exit(1)
print(source_code)


review_result = {
    "file_name": file_path,
    "security_score": 85,
    "total_issues": 1,
    "issue": "Missing Input Validation",
    "severity": "Medium",
    "suggestion": "Validate input before processing"
}

print(review_result)

report_path = "reports/review_report.json"
with open(report_path,"w",encoding="utf-8") as file:
    json.dump(review_result,file,indent=4)

print("Review report saved successfully!")