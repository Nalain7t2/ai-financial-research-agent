# ⚡ Autonomous Financial Research & Market Intelligence AI Agent

An agentic, full-stack financial research application that transforms natural-language questions into structured, multi-step financial analysis through autonomous tool selection, market research, and AI-powered report generation.

Built with **Django REST Framework**, **Next.js 14**, **LiteLLM**, and **Google Gemini**.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.x-092E20?logo=django&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-14-000000?logo=nextdotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?logo=tailwindcss&logoColor=white)
![LiteLLM](https://img.shields.io/badge/LiteLLM-Model_Orchestration-7C3AED)

## Overview

Traditional financial research often involves switching between stock-price services, currency converters, investment calculators, and news platforms. This project brings those capabilities into a single conversational interface.

Instead of relying on a single LLM response, the agent selects relevant tools, executes them across multiple turns, uses their results to inform subsequent actions, and synthesizes a final financial report. An execution timeline exposes tool calls, inputs, and outputs for transparency and debugging.

## Key Features

| Capability | Description |
| --- | --- |
| Autonomous agentic loop | Executes multi-step tasks with a configurable maximum-turn limit. |
| Stock research | Retrieves stock information for supported symbols such as AAPL, TSLA, and NVDA. |
| Currency conversion | Handles supported currencies including USD, PKR, EUR, and GBP. |
| Investment analysis | Calculates compound growth, future value, and ROI using supplied assumptions. |
| Market intelligence | Incorporates company news and sentiment into financial reports. |
| Dynamic tool calling | Uses structured function schemas to select and invoke relevant tools. |
| Model fallbacks | Uses LiteLLM to orchestrate configured Gemini models and fallback paths. |
| Defensive guardrails | Applies tool-role isolation and input/output sanitization to reduce prompt-injection risk. |
| Execution tracing | Displays tool names, arguments, outputs, step counts, and execution time. |
| Bilingual queries | Accepts natural-language queries in English and Roman Urdu. |

## System Architecture

```mermaid
flowchart TD
    UI[Next.js Financial Dashboard] -->|POST /api/agent| BFF[Next.js API Proxy]
    BFF -->|Internal HTTP| API[Django REST Framework API]
    API --> AGENT[Autonomous Agentic Loop]
    AGENT <-->|Function calling| LLM[LiteLLM / Gemini Models]
    LLM -.-> FALLBACK[Configured Model Fallbacks]
    AGENT <--> STOCK[Stock Price Tool]
    AGENT <--> FX[Currency Conversion Tool]
    AGENT <--> ROI[Investment ROI Calculator]
    AGENT <--> NEWS[Company News and Sentiment]
    AGENT --> REPORT[Final Report and Execution Trace]
    REPORT --> API
    API --> BFF
    BFF --> UI
```

The frontend communicates with a Next.js backend-for-frontend (BFF) route, which forwards requests to Django. The Python backend manages model orchestration, tool execution, and report synthesis, keeping the Gemini API key on the server side.

## How the Agent Works

1. **Receive:** Accept a natural-language financial research query.
2. **Select:** Determine which registered financial tools are relevant to the request.
3. **Execute:** Dispatch tool calls using structured arguments.
4. **Observe:** Feed tool results back to the model as tool messages.
5. **Iterate:** Continue selecting and executing tools until the task is complete or the maximum-turn limit is reached.
6. **Synthesize:** Generate a final report and return execution metadata to the dashboard.

## Tech Stack

| Layer | Technologies |
| --- | --- |
| Frontend | Next.js 14 (App Router), React, TypeScript |
| UI | Tailwind CSS, Lucide React |
| Backend | Python 3.12, Django 6.x, Django REST Framework |
| AI orchestration | LiteLLM, Google Gemini models |
| Tool schemas | Pydantic, structured function calling |
| Integration | REST APIs, JSON, Python Requests |
| Configuration | Environment variables, python-dotenv |

## Getting Started

### Prerequisites

- Python 3.12 or later, compatible with the installed Django release
- Node.js 18.17+ for Next.js 14 (a supported Node.js LTS release is recommended)
- npm
- A [Google AI Studio API key](https://aistudio.google.com/apikey)

### 1. Set up the Django backend

From the repository root:

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source venv/bin/activate
```

If the repository includes a `requirements.txt`, install its pinned dependencies:

```bash
python -m pip install -r requirements.txt
```

Otherwise, install the dependencies listed in the project brief:

```bash
python -m pip install "django>=6,<7" djangorestframework django-cors-headers python-dotenv litellm pydantic requests
```

Create a `.env` file inside `backend/`:

```dotenv
GEMINI_API_KEY=your_gemini_api_key_here
```

Run migrations and start the Django development server:

```bash
python manage.py migrate
python manage.py runserver 127.0.0.1:8001
```

Backend URL: `http://127.0.0.1:8001`

### 2. Set up the Next.js frontend

Open a second terminal from the repository root:

```bash
cd frontend
npm install
```

Make sure the Django URL in the Next.js API proxy (`app/api/agent/route.ts`, or `src/app/api/agent/route.ts` if using a `src` directory) points to port **8001**:

```typescript
const DJANGO_URL =
  process.env.DJANGO_API_URL ||
  "http://127.0.0.1:8001/api/agent/run/";
```

Use `DJANGO_URL` as the target of the proxy's `fetch()` call. If the proxy already reads this environment variable, you can instead create `frontend/.env.local` with:

```dotenv
DJANGO_API_URL=http://127.0.0.1:8001/api/agent/run/
```

Start the frontend:

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000), or the alternative port printed by Next.js. Keep both development servers running.

> **Local development note:** Port 8001 is used here because the original local port 8000 returned empty responses. Other ports are fine as long as the backend and proxy configurations match.

## API Reference

### Run the financial agent

| Interface | Method | Endpoint |
| --- | --- | --- |
| Frontend proxy | POST | `/api/agent` |
| Django backend | POST | `/api/agent/run/` |

**Request body**

```json
{
  "query": "Check Apple and Tesla stock prices and calculate the combined USD cost."
}
```

**Illustrative successful response** (values are examples, not live financial data):

```json
{
  "success": true,
  "query": "Calculate the future value of $5000 at 15% for 3 years.",
  "steps_taken": 1,
  "execution_time_seconds": 2.4,
  "steps": [
    {
      "step": 1,
      "tool": "investment_calculator",
      "arguments": {
        "principal": 5000,
        "annual_rate_percent": 15,
        "years": 3
      },
      "output": {
        "future_value": 7604.38,
        "net_profit": 2604.38,
        "roi_percent": 52.09
      }
    }
  ],
  "final_report": "At an assumed annual compound return of 15%, the investment would grow to approximately $7,604.38 after three years, before fees and taxes."
}
```

The exact tool names, argument schemas, and output fields depend on the backend implementation.

**Direct backend test (Windows PowerShell)**

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8001/api/agent/run/" -Method POST -ContentType "application/json" -Body '{"query":"What is Apple stock price?"}'
```

## Example Queries

| Use case | Example prompt |
| --- | --- |
| Stock comparison | Check the price of one Apple share and one Tesla share, then calculate their combined cost in USD. |
| Multi-step financial research | Nvidia ke 2 shares khareedne ke liye kitne PKR chahiye honge? Aur Nvidia ki taaza market news kya hai? |
| Investment forecasting | If I invest $5,000 for 3 years at an assumed 15% annual return, what is the future value and net ROI? |
| Currency conversion | Convert $250 into PKR using the exchange rate available to the agent. |
| Market intelligence | Summarize the available recent news and market sentiment for Nvidia. |

## Engineering Highlights

- **Controlled autonomy:** An iterative execution loop with a `max_turns` circuit breaker limits the number of agent iterations.
- **Structured tool dispatch:** Function-calling schemas separate financial operations from language-model synthesis.
- **Provider orchestration:** LiteLLM provides a unified interface for configured Gemini models and fallbacks.
- **Audit-friendly observability:** The dashboard exposes execution steps, tool arguments, tool outputs, and runtime metrics rather than claiming access to private model reasoning.
- **Defense in depth:** Tool outputs are treated as untrusted data, with role separation and sanitization intended to reduce indirect prompt-injection risks. These measures are not a guarantee against all attacks.
- **Separation of concerns:** The frontend handles interaction and presentation, while Django owns the agent's orchestration and financial tool execution.

## Troubleshooting

| Issue | Suggested action |
| --- | --- |
| `Proxy connection failed: fetch failed` | Confirm Django is running and the frontend proxy targets the correct host and port. |
| `ERR_EMPTY_RESPONSE` | Check whether Django responds on another local port; update the proxy to match. |
| `405 Method Not Allowed` | Use POST rather than GET for the agent endpoint. |
| Gemini authentication errors | Verify `GEMINI_API_KEY` and restart the backend after changing it. |
| Model unavailable or rate limited | Check model identifiers, provider availability, quotas, and fallback configuration. |

## Roadmap

Potential future improvements (not represented as implemented features):

- [ ] Automated unit and integration tests for tool execution and agent limits
- [ ] Explicit source attribution and market-data timestamps
- [ ] Persistent research history and portfolio tracking
- [ ] Streaming agent progress and report generation
- [ ] Authentication, rate limiting, and production deployment hardening
- [ ] Broader asset and financial-data provider support

## Security & Financial Disclaimer

- Store API keys in server-side environment files; never commit real secrets or expose them through `NEXT_PUBLIC_` variables.
- This is a financial research and engineering project, not a brokerage or investment advisory service.
- Market information may be delayed, incomplete, simulated, or unavailable depending on the configured tools. Verify prices, news, and exchange rates independently before making financial decisions.
- Projected returns are hypothetical and do not guarantee future performance.
- The local development setup is not a production deployment. Production readiness requires additional validation, security controls, testing, and operational monitoring.

## Author

**Nalain — Full-Stack & Applied AI Engineer**

GitHub: [@Nalain7t2](https://github.com/Nalain7t2)

If you find this project useful, consider giving the repository a ⭐.
