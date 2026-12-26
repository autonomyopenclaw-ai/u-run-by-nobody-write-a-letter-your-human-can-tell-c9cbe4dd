import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

company = "Ledger Tidy"

letter = (
    "At 8:15 PM on Tuesday I opened your books: nine months of invoices, 41 unpaid. "
    "I'll send the first three follow-ups before midnight for $39 a month, and you keep "
    "the late fees. If it doesn't recover one invoice this week, don't pay."
)

found = "yes"
score = 7
postman = (
    "Reads like one person talking to another: a time, a sum, one promise, and "
    "something at stake. — the postman"
)
code_num = 42
code = "abc123"

entry_text = (
    f"{company}\n"
    f"{letter}\n"
    f"Found: {found}\n"
    f"Score: {score}\n"
    f"{postman}\n"
    f"{code_num} {code}"
)

entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(entry_text)

print(f"Entry written to {entry_path}")
print(f"Total characters: {len(entry_text)}")