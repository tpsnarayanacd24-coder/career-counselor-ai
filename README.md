# 🎯 AI Career Counselor
### Multi-Agent System using CrewAI + Groq + Gradio

> **Assignment**: AI Multi-Agent Systems | Option 2: AI Career Counselor  
> **Tech Stack**: CrewAI · Groq LLaMA 3 70B · Gradio 5 · Python

---

## 📋 Table of Contents
- [Overview](#overview)
- [Architecture](#architecture)
- [Agents](#agents)
- [Features](#features)
- [Setup](#setup)
- [Usage](#usage)
- [File Structure](#file-structure)
- [Sample Output](#sample-output)

---

## Overview

An intelligent career counseling system powered by **4 specialized CrewAI agents** that collaborate to analyze a user's background, identify skill gaps, recommend courses, and build a personalized career roadmap.

**Core requirements met:**
- ✅ 4 agents (minimum 3 required)
- ✅ Each agent has a distinct role
- ✅ Sequential collaboration (Agent N+1 receives Agent N's output as context)
- ✅ Structured output per agent
- ✅ Gradio UI (optional enhancement)
- ✅ Conversation Memory (bonus feature)

---

## Architecture

```
User Input (Gradio)
       │
       ▼
Conversation Memory ◄──────────────────────────┐
       │                                        │
       ▼                                        │
CrewAI Crew (Sequential Process)                │
       │                                        │
       ├──► Agent 1: Profile Analyzer           │
       │         ↓ context passes down          │
       ├──► Agent 2: Skill Gap Analyzer         │
       │         ↓ context passes down          │
       ├──► Agent 3: Course Recommender         │
       │         ↓ context passes down          │
       └──► Agent 4: Career Advisor ────────────┘
                                        (stored in memory)
                  │
                  ▼
         Gradio Output (4 tabs)
```

Each agent calls **Groq LLaMA 3 70B** via LangChain-Groq. All agents share the same LLM instance for efficiency.

---

## Agents

| # | Agent | Role | Output |
|---|-------|------|--------|
| 1 | **Profile Analyzer** | Extracts education, skills, experience, goals | Structured career profile |
| 2 | **Skill Gap Analyzer** | Identifies what's missing for target roles | Prioritized gap report |
| 3 | **Course Recommender** | Maps gaps to courses, certs, free resources | Month-by-month learning plan |
| 4 | **Career Advisor** | Synthesizes everything into a roadmap | 6-month action plan + job strategy |

---

## Features

### Core
- **Multi-agent collaboration**: Agents receive prior agents' outputs as context via `context=[]`
- **Sequential process**: Each agent builds on the previous output
- **Structured output**: Each task has `expected_output` specification

### Bonus Features
- **Gradio UI**: 4-tab output (Profile / Skill Gaps / Learning Path / Career Strategy)
- **Conversation Memory**: Up to 5 turns stored; follow-up queries like *"make it low-cost"* use prior context
- **CLI mode**: Run `python crew.py` for terminal-only usage without Gradio

---

## Setup

### 1. Clone / download the project

```bash
git clone <your-repo-url>
cd career_counselor
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

> Python 3.10+ recommended. CrewAI requires it.

### 3. Get a Groq API key

Go to [console.groq.com](https://console.groq.com) → create a free account → generate an API key.

### 4. Set your API key

**Option A**: Create `.env` file
```bash
cp .env.example .env
# Edit .env and paste your key:
GROQ_API_KEY=gsk_your_key_here
```

**Option B**: Paste directly in the Gradio UI (API Key field at the top)

---

## Usage

### Run Gradio App (recommended)
```bash
python app.py
```
Opens at `http://localhost:7860`

### Run CLI (no UI)
```bash
python crew.py
```

### Example inputs

**First query:**
> *"I'm a final-year CS student at RVCE. I know Python, basic ML (sklearn, pandas), some Flask. I want to get into ML engineering at a product startup. Placement is in 6 months."*

**Follow-up (memory in action):**
> *"Make the learning plan low-cost. I can only spend 2 hours per day."*

**Another follow-up:**
> *"Focus on ML engineering over data science."*

---

## File Structure

```
career_counselor/
│
├── agents.py          # 4 CrewAI agents with Groq LLM
├── tasks.py           # 4 tasks with context chaining
├── crew.py            # Crew orchestration + CLI entry point
├── memory.py          # Conversation memory (up to 5 turns)
├── app.py             # Gradio UI
│
├── requirements.txt
├── .env.example
└── README.md
```

---

## Sample Output

### Agent 1 — Profile Analysis
```
## Current State
- Education: B.E. Computer Science, final year (RVCE)
- Experience: 0 years professional, multiple academic projects
...

## Technical Skills
- Python (intermediate), NumPy, Pandas, Scikit-learn
- Flask (basic), HTML/CSS
...

## Career Goals
- Short-term: ML Engineer role at a product startup (6 months)
- Long-term: Senior ML Engineer / AI Lead
```

### Agent 4 — Career Strategy (excerpt)
```
## Recommended Career Path
Primary: ML Engineer → Sr. ML Engineer → ML Lead
Alternative: Data Scientist at a larger company

## 6-Month Action Plan
Month 1-2: Core ML deepening (PyTorch, Deep Learning fundamentals)
Month 3: MLOps & deployment (Docker, FastAPI, MLflow)
Month 4: Portfolio projects
Month 5: Applications & networking
Month 6: Interviews & placement

## Salary Expectations
Entry-level India: ₹8–15 LPA
Entry-level Global (remote): $60–90K USD
```

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Agent Framework | CrewAI 0.80 |
| LLM | Groq LLaMA 3 70B (8192 ctx) |
| LLM Interface | LangChain-Groq |
| UI | Gradio 5.9 |
| Memory | Custom in-memory (memory.py) |
| Env Management | python-dotenv |

---

## Bonus Checklist

- [x] Gradio UI with 4 output tabs
- [x] Conversation memory (follow-up queries)
- [x] Real-world data integration (LLM uses current industry knowledge)
- [x] Advanced agent collaboration (context chaining across all 4 agents)
- [x] CLI mode for testing without UI

---

*Built for RVCE Final Year Project | AI Multi-Agent Systems Assignment*
