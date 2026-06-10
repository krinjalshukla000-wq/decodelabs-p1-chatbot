# 🤖 DecoBot — Rule-Based AI Chatbot

**DecodeLabs Industrial Training | Batch 2026 | Project 1**

---

## 📌 Project Overview

A rule-based AI chatbot built using pure Python control flow and dictionary-based intent matching.  
This is **Project 1** of the DecodeLabs AI track — the foundation phase before machine learning.

> *"Before you manage the chaos of a probability engine, you must master the precision of a logic engine."*  
> — DecodeLabs Architecture Briefing, Module 01

---

## 🏗️ Architecture: IPO Model

```
INPUT (Raw Feed)
    └── Sanitization & Normalization (.lower().strip())
            └── PROCESS (Logic Skeleton)
                    └── Intent Matching via Dictionary O(1)
                            └── OUTPUT (Feedback Loop)
                                    └── Response Generation
```

### Why Dictionary over If-Elif?

| Approach | Complexity | Scalability | Status |
|---|---|---|---|
| If-Elif Ladder | O(n) — Linear | Poor (High Tech Debt) | ❌ Anti-Pattern |
| Dictionary `.get()` | O(1) — Constant | Excellent | ✅ Professional |

---

## ✅ Project 1 Specification Checklist

- [x] **INPUT LOOP** — Continuous `while True` cycle
- [x] **SANITIZATION** — Handles case & whitespace
- [x] **KNOWLEDGE BASE** — Dictionary with 15+ intents
- [x] **FALLBACK** — Default response for unknown inputs
- [x] **EXIT STRATEGY** — Clean `break` command

---

## 🚀 How to Run

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/decodelabs-p1-chatbot.git
cd decodelabs-p1-chatbot

# Run the chatbot (Python 3.x required, no dependencies)
python chatbot.py
```

---

## 💬 Sample Interaction

```
==================================================
  DecoBot — Rule-Based AI Chatbot
  DecodeLabs | Batch 2026
  Type 'help' for commands | 'exit' to quit
==================================================

You: hello
DecoBot: Hey! I'm DecoBot. How can I help you today?

You: what is ai
DecoBot: AI is the simulation of human intelligence by machines using logic, data, and algorithms.

You: joke
DecoBot: Why do programmers prefer dark mode? Because light attracts bugs! 🐛

You: exit
DecoBot: Shutting down DecoBot. Bye!
```

---

## 🧠 Key Concepts Demonstrated

- **Control Flow** — `while` loop, `break`, `continue`
- **Data Structures** — Dictionary (Hash Map) for O(1) lookup
- **Input Sanitization** — `.lower().strip()` normalization
- **White Box AI** — Fully traceable, zero hallucination risk
- **IPO Model** — Input → Process → Output pipeline

---

## 📂 Project Structure

```
decodelabs-p1-chatbot/
│
├── chatbot.py      # Main chatbot logic
└── README.md       # This file
```

---

## 👤 Author

**Krinjal Shukla**  
B.Tech (CSE) | Inderprastha Engineering College  
AI Industrial Training Intern | DecodeLabs Batch 2026

---

*Part of the DecodeLabs AI Engineering Track — Project 1 of N*
