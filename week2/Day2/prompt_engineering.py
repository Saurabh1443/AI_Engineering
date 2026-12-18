from ResumeParser.settings import client, model, response_format

def llm_ans(messages):


    response = client.chat.completions.create(model=model, messages=messages)
    ans = response.choices[0].message.content
    return ans

system_prompt = """
# ROLE
You are a support assistant at a mobile/laptop company.

# TASK
Classify the customer complaint into exactly one category.

# CONSTRAINTS
- The only allowed categories are: billing, technical, return, other.
- Choose the single best match. Do not invent new categories.

# OUTPUT FORMAT
Reply with one lowercase word only: billing, technical, return or other.
No punctuation, no explanation.

# EXAMPLES
Complaint: I want a refund for my laptop.
Answer: return

Complaint: I was charged twice for my order.
Answer: billing

Complaint: My phone screen keeps flickering.
Answer: technical

Complaint: My girlfriend left me.
Answer: other

# FALLBACK
If the complaint is unrelated to billing, technical issues or returns, answer: other
"""

user_prompt = """<complaint>
My laptop is not working.
</complaint>
Classify this complaint."""

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_prompt},
]


print(llm_ans(messages))