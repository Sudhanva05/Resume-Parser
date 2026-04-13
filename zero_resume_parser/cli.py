import argparse
import json
import os

from zero_resume_parser.parser import parse_resume


def main():
    parser = argparse.ArgumentParser(
        description="Parse resume and output structured JSON"
    )

    parser.add_argument("file", help="Path to resume file (PDF/DOCX)")
    parser.add_argument(
        "-o", "--output",
        help="Output JSON file (optional)",
        default=None
    )

    args = parser.parse_args()

    file_path = args.file

    if not os.path.exists(file_path):
        print("❌ File not found")
        return

    print("📄 Parsing resume...")
    result = parse_resume(file_path)

    # Determine output file
    output_file = args.output or file_path + ".json"

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4, ensure_ascii=False)

    print(f"✅ Parsed successfully!")
    print(f"📁 Saved to: {output_file}")