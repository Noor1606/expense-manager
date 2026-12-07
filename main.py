import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = "openai/gpt-oss-120b"

# 1. Read the text file
with open("expenses.txt", "r", encoding="utf-8") as file:
    text = file.read()

# 2. Build the prompt
prompt = f"""
Extract all the expenses from the text below.

For each expense, return:
- amount: the amount of money (a number)
- category: one of Food, Transport, Bills, Entertainment, Shopping, Other
- description: a short description of what was bought

Return ONLY a JSON array, with no extra text.

Text:
{text}
"""

# 3. Send to the AI
response = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": prompt}],
)

answer = response.choices[0].message.content

# 4. Convert the answer to a Python list
expenses = json.loads(answer)

for expense in expenses:
    print(expense)

# 5. Save to a JSON file
with open("expenses.json", "w", encoding="utf-8") as file:
    json.dump(expenses, file, indent=2)

print("Saved to expenses.json")

# 6. Summary
print()
print("=== Summary ===")

# Total
total = 0
for expense in expenses:
    total += expense["amount"]

print("Total:", total)

# By category
by_category = {}

for expense in expenses:
    category = expense["category"]
    amount = expense["amount"]

    if category in by_category:
        by_category[category] += amount
    else:
        by_category[category] = amount

for category, amount in by_category.items():
    print(category + ":", amount)

# Biggest expense
biggest = max(expenses, key=lambda e: e["amount"])

print("Biggest:", biggest["description"], biggest["amount"])