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
