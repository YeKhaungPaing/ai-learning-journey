# Day 01: How LLMs work + your first API call

An LLM (large language model) does one job: it reads text and guesses the **next token** (a small chunk of text, often part of a word). It adds that token on and guesses again, over and over, until it's done. Your Python program talks to it over the internet: you send a list of messages, and you get a reply back. It works like calling a function in C: arguments go in, a return value comes out, and **nothing is remembered between calls**.

**Full example (`01_first_call.py`):**

```python
# Day 01: How LLMs work - your first API call
import anthropic
from dotenv import load_dotenv

load_dotenv()                           # loads ANTHROPIC_API_KEY from the .env file
client = anthropic.Anthropic()          # finds your API key automatically

response = client.messages.create(
    model="claude-opus-5-5",            # which model to use
    max_tokens=1000,                    # most tokens the reply may use (thinking counts too)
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

**Real run** (your wording and numbers will be a little different each time, because the model picks tokens with some randomness):

```
Reply: A token is a small unit that represents something else. In AI language models, it's a chunk of text (like a word, part of a word, or punctuation mark) that the model reads and generates, while in security and crypto it's a piece of data representing access rights, identity, or value.
Input tokens: 19
Output tokens: 236
Stop reason: end_turn
```

Notice: the reply is ~60 words, but output tokens is 236. That's because Claude **thinks before answering**, and thinking tokens count as output too. When I first tried `max_tokens=200`, it ran out mid-sentence and the stop reason was `max_tokens`.

**The 3 key rules:**

1. **Everything is tokens.** You pay per token, and limits are counted in tokens. In English, 1 token is about 4 characters, or ¾ of a word. `max_tokens` caps the reply. If the reply hits that cap, it gets cut off and `stop_reason` says `max_tokens` instead of `end_turn`.
2. **The model has no memory.** `messages` is everything it knows in that call. To have a conversation, you keep the chat in a list and send the **whole list** every time. All of it has to fit in the **context window**, the most tokens one call can hold (about 1 million on Claude Opus 5.5).
3. **Replies are a bit random.** The model gives every possible next token a probability, then picks one, like rolling weighted dice. **Temperature** is the classic setting for this: low means predictable, high means creative. The newest Claude models set it themselves, and sending `temperature` gives an error. On Claude you use `effort` (`low` / `medium` / `high`) instead, which sets how hard it thinks.

**Run it:** `pip install anthropic python-dotenv`. Make a file called `.env` in the repo folder containing `ANTHROPIC_API_KEY=your-key` (it's in `.gitignore`, so it never gets pushed). Then run `python day-01-how-llms-work\01_first_call.py`.

---

## Mini project: Chat with memory (`01_chat.py`)

Turn the example into a chatbot that keeps running. You type, it replies, and it **remembers** what you said earlier. After each reply, print the input token count. Type `quit` to stop.

Example run:

```
You: Hi, my name is Ye and I'm learning C.
Claude: Nice to meet you, Ye! C is a great first language...
(input tokens: 21)
You: Give me one tip for pointers.
Claude: Always initialise them, even if it's just to NULL...
(input tokens: 74)
You: What's my name?
Claude: Your name is Ye!
(input tokens: 131)
You: quit
```

**Read the question first:**

1. What's the same as the example? (The client, the `messages.create` call, and printing the text blocks.)
2. What's new? It runs in a loop, reads your typing with `input()`, and keeps a `messages` list that grows. After you type, what do you append to the list? After Claude replies, what do you append? (Hint: `"role": "user"` and `"role": "assistant"`.)
3. Why does the input token count go up every turn?

Tip: copy `01_first_call.py` to start. Make `messages = []` before the loop, and use `while True:` with `break` when you type `quit`. Paste it here when it runs.
