import json
from zero_resume_parser.parser import parse_resume

result = parse_resume("SudhanvaJRao_Resume-Final.pdf")

# Save to JSON file (pretty format)
with open("output.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=4, ensure_ascii=False)

print("Output saved to output.json")