# 🧠 My AI / Machine Learning Journey

I'm learning AI engineering my own way, one topic a day, and posting every step here.
I'm also learning C and C++ alongside this, so each day is about 1.5 to 3 hours.

**Goal:** in 17 days, go from "what is a token?" to building my own personal assistant
(a mini Jarvis) that runs in the cloud and controls my home PC and laptop.

> This repo holds the **learning steps only**: lessons, notes and small experiments.
> The final assistant project lives in a separate private repo.

## 🗺️ Roadmap

| Day | Topic | Status |
|----:|-------|:------:|
| 1 | [How LLMs work: tokens, context window, temperature + first API call](day-01-how-llms-work/) | ✅ |
| 2 | Prompt engineering: system prompts, few-shot examples, structured JSON output | ⬜ |
| 3 | Context engineering: what goes in the context window, summarizing, memory | ⬜ |
| 4 | Embeddings and vector search: a tiny "search my notes" demo | ⬜ |
| 5 | RAG: answering questions from my own files | ⬜ |
| 6 | Evals part 1: test sets and scoring outputs | ⬜ |
| 7 | Tool use and function calling | ⬜ |
| 8 | The agent loop: think, act, observe | ⬜ |
| 9 | MCP (Model Context Protocol) | ⬜ |
| 10 | Agent skills: reusable instructions and tools | ⬜ |
| 11 | Computer control: opening apps, files and browsers safely | ⬜ |
| 12 | Evals part 2: testing agents, guardrails, confirmations | ⬜ |
| 13 | Architecture: cloud "brain" + agents on my devices | ⬜ |
| 14 | Local agent that runs commands and opens apps | ⬜ |
| 15 | Voice in/out + memory | ⬜ |
| 16 | Connecting devices to the cloud and deploying | ⬜ |
| 17 | Polish, demo video, launch 🚀 | ⬜ |

Days 13 to 17 here are write-ups of what I learned. The assistant's code itself stays private.

## ⚙️ Setup (once)

```bash
git clone <this repo>
cd ai-learning-journey
python -m venv .venv
# Windows: .venv\Scripts\activate    Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Then sign in to the Claude API with one of these:

1. **Browser sign-in (easiest):** install the `ant` CLI and run `ant auth login`. No key to copy.
2. **API key:** create one at https://platform.claude.com and set it as an environment variable:
   `setx ANTHROPIC_API_KEY "your-key"` on Windows (then open a new terminal), or
   `export ANTHROPIC_API_KEY="your-key"` on Mac/Linux.

Never commit an API key. If you do by accident, delete the key in the console right away.

## 📁 How each day is laid out

```
day-XX-topic/
├── README.md        ← short lesson: idea, table, one example + output, key idea, mini project
├── XX_example.py    ← the example from the lesson
└── XX_project.py    ← my mini project solution
```
