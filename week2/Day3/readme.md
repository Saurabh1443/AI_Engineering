## ReAct: Reasoning + Action

# The bigger question how does AI tools generates responses on the data for which they are not trained yet. For ex today's weather or todays flight from place A to place B. or what's the playing 11 for today's cricket match.

  In order to handle such questions the LLM's are being integrated/wired with multiple such tools. For ex: a tool calling weather API and showing today's result or it calls MakeMyTrip api to show you today's flight list or the ISPN API to show today's match result.

  But the bigger scenario/question is how does LLM's decide which tools to call by just looking at the given prompt as any prompt may require calling multiple tools?

  Here comes the ReAct(Reasoning + Action) concept,
  
    ReAct is a simple idea: instead of answering in one shot, the LLM works in a **loop** of thinking, acting and looking at the result, just like a person would.

### The 3 words to remember

- **Thought (Reasoning)**: the LLM thinks "what do I need to find out next?"
- **Action**: the LLM picks a tool and says what input to give it, e.g. `get_weather("Mumbai")`.
- **Observation**: the tool's result, which is given back to the LLM so it can think again.

The loop is: **Thought → Action → Observation → Thought → ... → Final Answer**

### Example prompt

> "I want to fly from Delhi to Mumbai today. Find me the cheapest flight and tell me if I should carry an umbrella."

This one question needs two different tools (flights and weather), and the LLM was not trained on today's data. Here is how ReAct handles it:

```
Thought 1: I need today's flights from Delhi to Mumbai. I should use the flight search tool.
Action 1: search_flights(from="Delhi", to="Mumbai", date="today")
Observation 1: [IndiGo 6:00 PM Rs 4,500, Air India 8:00 PM Rs 5,200, Akasa 9:30 PM Rs 4,800]

Thought 2: The cheapest is IndiGo at Rs 4,500. Now I need the weather in Mumbai.
Action 2: get_weather(city="Mumbai")
Observation 2: Rain, 80% chance, 28°C

Thought 3: I have both answers now. I can reply.
Final Answer: The cheapest flight is IndiGo at 6:00 PM for Rs 4,500. Mumbai has an 80% chance of rain, so carry an umbrella.
```

### So how does the LLM decide which tool to call?

1. **We give it a list of tools in the prompt**, each with a name, a short description and the inputs it needs. For example, `get_weather(city)`: "gives the current weather of a city". The LLM picks a tool by matching the question to these descriptions. So **clear tool descriptions matter a lot**, just like clear category definitions in the classification prompt.
2. **We tell it the format to follow**: Thought, Action, Observation, Final Answer.
3. **It takes one step at a time**, and each step depends on the last result. In the example it can't search weather before it knows it is going to Mumbai, and it can't pick the cheapest flight before it sees the list.

### Important: the LLM does NOT run the tools

The LLM only **writes text** saying which tool it wants and with what input. **Our code** reads that text, runs the tool, and pastes the result back into the conversation as the Observation. Then the LLM is called again.

```python
messages = [system_prompt_with_tools, user_question]

for step in range(MAX_STEPS):                 # limit, so it can't loop forever
    reply = llm(messages)                     # LLM thinks and picks a tool
    if "Final Answer:" in reply:
        print(reply)
        break
    tool_name, tool_args = parse(reply)       # read which tool the LLM chose
    result = tools[tool_name](**tool_args)    # OUR code calls the real tool
    messages.append(reply)                    # keep the LLM's thought
    messages.append(f"Observation: {result}") # give it the tool's result
```

### Problems to remember

- **Slower and costlier**: each step is a separate LLM call.
- **It can loop or get stuck**, so always set a maximum number of steps.
- **Wrong tool choice** happens when tool descriptions are vague or overlap.
- **The LLM can make up an Observation** instead of waiting for the real one. To prevent this, stop its output at the word `Observation:` so our code fills it in.

### Note

Today's APIs (OpenAI, Groq, Claude) have **built-in tool calling (function calling)**. You pass the tools as JSON and the model replies with a structured request like `{"tool": "get_weather", "args": {"city": "Mumbai"}}`. It is the same ReAct loop, but cleaner than parsing text.

### One-line summary

ReAct = the LLM **thinks** about what is missing, **calls a tool** to get it, **reads the result**, and repeats until it can give the final answer.