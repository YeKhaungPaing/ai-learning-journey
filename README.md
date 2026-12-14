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

## 🎮 Side track: learn ML by building games

Small games where an AI learns by trial and error (reinforcement learning). Pure Python first, no installs, explained from zero.

| Game | What the AI learns | Status |
|---:|---|:---:|
| 01 | [Treasure Robot: walk down a hallway to the treasure](games-01-treasure-robot/) | ✅ |
| 02 | Maze Runner: find a path through a 2D maze | ⬜ |
| 03 | Snake / Catch: play a tiny arcade game | ⬜ |
| 04 | Tiny brain: swap the score table for a small neural network | ⬜ |
| 05 | Learn to walk: a stick figure learns to walk | ⬜ |

## ⚙️ Setup (once)

```bash
git clone <this repo>
cd ai-learning-journey
python -m venv .venv
# Windows: .venv\Scripts\activate    Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Then get an API key at https://platform.claude.com, make a file called `.env` in the repo folder, and put this one line in it:

```
ANTHROPIC_API_KEY=sk-ant-...your key...
```

`.env` is in `.gitignore`, so it never gets pushed.

Never commit an API key. If you do by accident, delete the key in the console right away.

## 📁 How each day is laid out

```
day-XX-topic/
├── README.md        ← short lesson: idea, table, one example + output, key idea, mini project
├── XX_example.py    ← the example from the lesson
└── XX_project.py    ← my mini project solution
```
