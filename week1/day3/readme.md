Tokens are the small pieces of text that a model reads and writes. A token can be a whole word, part of a word, or a punctuation mark.
For example, "I love unbelievable stories!" might be split like this:

I |  love |  un | believ | able |  stories | !

The exact split differs between models. In English, 100 tokens is roughly 75 words.
Tokens matter because usage limits and pricing are counted in them, and every model has a maximum number it can handle at once.

Each token has an ID number in the model's fixed list of tokens, called its vocabulary. The model only ever works with numbers.

Text to tokens: I love cats → I |  love |  cats
Tokens to IDs: for example 40 | 3021 | 11875 (made-up values)
IDs to vectors: each ID is used to look up a long list of numbers, called an embedding, which captures something about the token's meaning and use

The model then does its calculations on those vectors and predicts the ID of the next token, which is turned back into text.

SO the message which we send to LLM are being split to numbers(tokens) then LLP process using that tokens and then generate response in the form of tokens itself and then that token are being converted to native language like English.

so for any conversation total token usage calaulation will be (Total token of request message + Total token of response message)

If we stop any LLM by explicitely specifying max_completion_token, then the reason to finish will be length otherwise it will be stop

