# Day 01: How LLMs work

An LLM (large language model) does one job: **read some text and guess the next token**.
It adds that token to the text and guesses again, over and over, until it stops.
It has **no memory**. Each call only knows what you send in that call, like a C function with no global variables.

| Word | What it means | Example |
|---|---|---|
| token | a chunk of text the model reads (often part of a word) | `"unbelievable"` → `un` `believ` `able` |
| context window | the most tokens one call can hold: your message, the chat so far, and the reply | about 1,000,000 tokens on Claude Opus 5.5 |
| max_tokens | the most tokens the reply is allowed to use | `max_tokens=200` |
| temperature | how random the next-token pick is (low = predictable, high = creative) | Claude's newest models set this themselves |
| stop_reason | why the reply ended | `end_turn` = finished, `max_tokens` = cut off |

Rule of thumb: 1 token ≈ 4 English characters, or about ¾ of a word. You pay per token.

> **Note:** the newest Claude models don't accept a `temperature` setting anymore (sending one gives an error).
> You still need the idea, because many other models and tutorials use it.
> On Claude you control `effort` instead, which sets how hard the model thinks.

**Full example (`01_first_call.py`):**

```python
# Day 01: How LLMs work - your first API call
import anthropic

client = anthropic.Anthropic()          # finds your API key or `ant auth login` sign-in

response = client.messages.create(
    model="claude-opus-5-5",            # which model to use
    max_tokens=200,                     # most tokens the reply may use
    messages=[
        {"role": "user", "content": "In one sentence, what is a token?"}
    ],
)

for block in response.content:         # the reply is a list of blocks; print the text ones
    if block.type == "text":
        print("Reply:", block.text)

print("Input tokens:", response.usage.input_tokens)
print("Output tokens:", response.usage.output_tokens)
print("Stop reason:", response.stop_reason)
```

**Output** (your wording and numbers will be a little different, because the model samples randomly):

```
Reply: A token is a small chunk of text, like a word or part of a word, that a language model reads and writes.
Input tokens: 18
Output tokens: 27
Stop reason: end_turn
```

**Run it:** `pip install anthropic`, sign in with `ant auth login` (or set the `ANTHROPIC_API_KEY` environment variable), then `python 01_first_call.py`.

**The key idea:** `messages` is everything the model knows. If it's not in `messages`, the model doesn't know it.

---

## Mini project: "Chat with memory"

Make a chatbot that runs in a loop. You type a message, it replies, and it **remembers** what you said earlier.
After every reply, print how many input tokens were sent. Type `quit` to stop.

Test it: tell it your name, chat for 2 more turns, then ask "What's my name?"

**Read the question first:**
1. The model has no memory, so where do I have to store the conversation? (Hint: a Python list.)
2. What do I add to that list after I type, and what do I add after it replies? (Hint: `"role": "user"` and `"role": "assistant"`.)
3. What happens to the input token count each turn, and why?

Answer those three questions before you type any code.

Save it as `01_chat.py` and paste it here when it runs.
