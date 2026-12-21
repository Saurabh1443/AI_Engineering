from ResumeParser.settings import client, model, response_format
from Day3.prompt import system_prompt
import re
from time import sleep

#tools
def get_product_price(product):
    if product == "iphone 17":
        return 2000
    elif product == "iphone 15":
        return 500
    else:
        return 0

def calculator(expression):
    try:
        return eval(expression)
    except Exception as ex:
        return f"Calc error {ex}"  

tools = {
    "get_product_price": get_product_price,
    "calculator": calculator
}    

def run_agent(question):
    messages = [
        {
            "role":"system",
            "content":system_prompt
        },
        {
            "role":"user",
            "content":question
        },
    ]

    for step in range(5):
        print("\n------------------")
        print("STEP", step + 1)
        print("------------------")

        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0
        )

        answer = response.choices[0].message.content

        print(answer)

        # Agent has finished
        if "Final Answer:" in answer:
            break

        # Find the Action
        match = re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            answer
        )

        if match:

            tool_name = match.group(1)

            tool_input = match.group(2)

            tool_input = tool_input.strip().strip('"')

            # Run the tool
            if tool_name in tools:

                tool = tools[tool_name]

                observation = tool(tool_input)

            else:

                observation = "Tool not found"


            print(
                "Observation:",
                observation
            )


            # Add LLM response to memory
            messages.append({
                "role": "assistant",
                "content": answer
            })


            # Give tool result back to LLM
            messages.append({
                "role": "user",
                "content":
                    "Observation: "
                    + str(observation)
            })
            print(messages)
            sleep(5)


prompt="""
I have 5000 rupees. What is the price of an iphone 17?
and how much money will I have left?
"""
run_agent(prompt)