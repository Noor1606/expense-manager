import json                          
import os 
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
client=Groq(api_key=os.getenv("GROQ_API_KEY")) 
MODEL = "openai/gpt-oss-120b"
with open("expenses.txt","r",encoding="utf-8") as file:
    text=file.read() 
    print(text)
    prompt = f"""
Extract all the expenses from the text below.
for each expenses return : 
-amount : the amount of money(a number)
-category: one of Food, Transport, Bills, Entertainment, Shopping, Other
 - description: a short description of what was bought   
 Return ONLY a JSON array, with no extra text
 Text:
{text}
"""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role":"user","content":prompt}],

    )
    answer = response.choices[0].message.content

expenses = json.loads(answer)        # 👈 loads

print(type(expenses))

for expense in expenses:             # 👈 expenses
    print(expense)
