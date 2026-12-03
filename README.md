# ⚡ Autonomous Financial Research & Market Intelligence AI Agent

A production-grade, full-stack autonomous AI Agent capable of multi-step reasoning, dynamic financial tool execution, currency conversions, ROI calculations, and market sentiment analysis.

Built with **Django REST Framework**, **Next.js 14 (App Router)**, **LiteLLM Multi-Model Fallbacks**, and **Tailwind CSS**.

---

## 🏗️ System Architecture

```text
                      [ Next.js 14 Frontend UI ]
                                  │ (POST /api/agent)
                                  ▼
                     [ Next.js BFF API Proxy ]
                                  │ (Internal HTTP)
                                  ▼
               [ Django REST Framework Controller ]
                                  │
                                  ▼
                 [ Autonomous Agentic Loop Engine ]
                                  │
       ┌──────────────────────────┴──────────────────────────┐
       ▼                          ▼                          ▼
[ Stock Price Engine ]   [ Currency Converter ]    [ Investment ROI Calc ]
 (AAPL, TSLA, NVDA)        (USD, PKR, EUR, GBP)     (Compound Growth / APY)
                                  │
                                  ▼
                   [ Company Sentiment & News ]
                     (Injection-Guarded Feeds)

🌟 Key Engineering Highlights
Multi-Step Agentic Loop: Implements an autonomous while execution loop with circuit-breaker controls (max_turns) allowing the agent to plan, invoke tools sequentially, and synthesize findings.
Dynamic Tool Dispatching: Semantic tool selection schema adhering to the OpenAI/LiteLLM function-calling specification.
Defensive AI Security: Integrated Indirect Prompt Injection guardrails with strict role: "tool" isolation and data sanitization.
Multi-Provider Fallback Resilience: High availability architecture using LiteLLM to fall back across Gemini models seamlessly.
Execution Step Tracing: Emits step-by-step reasoning logs (tool, arguments, output) rendered as an interactive UI timeline for auditability.
🛠️ Tech Stack
Backend: Python 3.12, Django 6.x, Django REST Framework, LiteLLM, Pydantic
Frontend: Next.js 14 (App Router), TypeScript, Tailwind CSS, Lucide Icons
AI Models: Google Gemini 3.5 Flash Lite (with automated multi-model fallbacks)
🚀 Quickstart Guide
1. Prerequisites
Python 3.10+
Node.js 18+
Google AI Studio API Key
2. Backend Setup (Django)
Bash

cd backend

# Create & activate virtual environment
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install django djangorestframework django-cors-headers python-dotenv litellm pydantic requests

# Create .env file
echo "GEMINI_API_KEY=your_gemini_api_key_here" > .env

# Run migrations & start server
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
3. Frontend Setup (Next.js)
Bash

cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
Open http://localhost:3000 or http://localhost:3001 in your browser.

🧪 Example Queries
"Nvidia ke 2 shares khareedne ke liye kitne PKR chahiye honge? Aur Nvidia ki taaza market news kya hai?"
"Check current prices of Apple and Tesla and compute combined USD cost."
"If I invest $5,000 in a tech stock for 3 years at 15% annual return, what is my net ROI and future value?"
👤 Author
Nalain - Full-Stack & Applied AI Engineer
GitHub: @Nalain7t2                     