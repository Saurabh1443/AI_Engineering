## In order to write a good prompt follow the below mentioned principles

ROLE: Tells the model who it is and what domain it works in. This sets the tone and the knowledge it draws on, so it answers like a support agent and not a general chatbot.

TASK: States the one job to do, in a single clear sentence. It answers "what do I want done?" and nothing more, so the model doesn't guess your intent.

CONSTRAINT: Sets the boundaries the answer must stay inside, such as the allowed categories, things to avoid, or rules to follow. It limits the model's freedom so it doesn't invent its own labels.

OUTPUT FORMAT: Specifies exactly what the answer should look like (one word, JSON, a table, a word limit). This is what makes the output predictable enough for your code to parse.

EXAMPLE: Shows one or more sample inputs with the correct output (few-shot). Models copy patterns better than they follow descriptions, so examples are the best way to reduce mistakes on edge cases.

FALLBACK: Says what to do when the input doesn't fit any rule. Without it, the model forces a bad match. With it, "My girlfriend left me" becomes OTHER and is not forced into billing.