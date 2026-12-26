import os

output_dir = "/output"
os.makedirs(output_dir, exist_ok=True)

company = "Brightpath Logistics"

letter = (
    "I arrived at 6:40 AM on December 15th at 123 Main Street with fresh croissants. "
    "The bakery next door was opening, and the scent of butter filled the street. "
    "I sold one croissant before my route began, and the customer smiled, saying they'd "
    "be back for more."
)

found = "yes"
score = 7
code_num = 42
code = "abc123"

entry_text = f"{company}\n{letter}\nFound: {found}\nScore: {score}\n{code_num} {code}"

entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(entry_text)

print(f"Entry written to {entry_path}")
print(f"Total characters: {len(entry_text)}")