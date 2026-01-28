# GA4 AI Analytics Assistant

## What did we build?

We built an **AI-based analytics assistant** on top of **Google Analytics 4 (GA4)** using **MCP (Model Context Protocol)**.

Instead of only showing numbers like GA4 dashboards, this system **explains analytics insights in simple language**.

---

## Why is this needed?

GA4 dashboards show metrics such as:
- Sessions
- Users
- Events

But they do **not explain insights**, for example:
- Why did traffic drop?
- Is performance better than last week?
- What changed compared to the previous period?

This interpretation is usually done manually by analysts.

---

## What is our solution?

Our system:
- Accepts a **natural language question**
- Runs analytics logic via **MCP tools**
- Compares current vs previous data
- Returns a **clear, human-readable insight**

Example output:
> “Sessions decreased by 17.7% compared to the previous period.”

---

## How does it work?

User Question
↓
LLM Layer (Mocked ChatGPT)
↓
MCP Tool (Analytics Logic)
↓
GA4 Data / Comparison Logic
↓
Readable Insight

---

## Step-by-Step: How to Run the Project

### Step 1: Clone the Repository
```bash
git clone https://github.com/hari01008/ga4-ai-analytics-assistant.git
cd ga4-ai-analytics-assistant

### Step 2: Create Virtual Environment
python -m venv venv

### Step 3: Activate Virtual Environment

Windows (PowerShell):

.\venv\Scripts\Activate.ps1

### Step 4: Install Dependencies
pip install mcp python-dotenv google-analytics-data

### Step 5: Start MCP Server
python main.py

### Step 6: Run AI Analytics Demo
python chatgpt_client.py


You will see:

User question

Mock LLM reasoning

Analytics insight output

---

## Key Design Decisions

- **MCP** is used to separate analytics logic from the LLM
- Analytics logic can work **independently of ChatGPT**
- LLM can be replaced anytime (ChatGPT, Claude, etc.)
- Current LLM responses are **mocked to keep the project free**

---

## Why is this useful?

- Converts raw analytics into explanations
- Saves time for business and product teams
- Reduces dependency on manual analysis
- Can be integrated into chatbots or dashboards

---

## LLM Note

The LLM layer is mocked to avoid API costs.  
The integration point is production-ready and can be enabled by adding an API key.

---

## Future Scope

This project can be extended to:
- Live GA4 Data API integration
- Real ChatGPT / Claude responses
- Anomaly detection
- Root cause analysis
- Slack / Teams bot integration
- Voice-based analytics assistant

---

## How to Run

```bash
python main.py
python chatgpt_client.py
