# 🚀 Multi-LLM Gateway

**Cost-optimized, fault-tolerant multi-LLM routing gateway built with FastAPI.**  
Supports dynamic provider prioritization, automatic fallback, prompt optimization, token-based cost tracking, and a real-time monitoring dashboard.

🔗 Repo: [`https://github.com/Shehjad2019/multi-llm-gateway`](https://github.com/Shehjad2019/multi-llm-gateway)

---

## 📌 Overview

This project is a **scalable microservice** designed to intelligently route natural language requests to multiple Large Language Model (LLM) providers based on cost and reliability.  
It includes a user-friendly dashboard for real-time analytics and observability, allowing developers to monitor usage, cost, provider health, latency, and more.

---

## 🧠 Why This Project?

LLM usage can be expensive and unreliable if used directly:

- Some LLM providers are cheaper but less reliable  
- Some providers may fail or limit requests  
- Token usage directly impacts cost  
- No visibility into usage trends

This gateway solves those challenges by:

- ✔ Choosing cheapest provider first  
- ✔ Automatically falling back when a provider fails  
- ✔ Tracking token usage & cost per request  
- ✔ Providing observability via a dashboard

---

## 💡 Key Features

### 🧠 Smart Routing

- Dynamically sorts providers by cost  
- Routes to the cheapest available provider  
- Fallback if provider fails  

### 💰 Cost Optimization

- Token counting and cost calculation per request  
- Prompt optimization for large inputs  
- Total cost aggregated in dashboard  

### 🩺 Reliability

- Provider health monitoring (success/failure)  
- Latency calculation per provider  
- Success rate percentage tracking  

### 📊 Observability & Dashboard

- Usage statistics (total tokens, cost, requests)  
- Provider usage bar chart  
- Provider health and analytics  
- Prompt optimization warnings  
- Request history display  

### ⚡ Prompt Optimization (Optional)

- Automatically trims overly large prompts to reduce cost  

---

## 📂 Project Structure

```text
multi-llm-gateway/
│
├── src/
│   ├── main.py              # FastAPI app initialization
│   ├── router.py            # Routing logic + optimization
│   ├── logger.py            # Logging logic (JSON logs)
│   ├── providers/
│   │   ├── base_provider.py   # Provider abstract class
│   │   ├── groq_provider.py   # Groq integration
│   │   └── openai_provider.py # OpenAI integration
│   └── utils/
│       ├── token_counter.py   # Token counting
│       └── cost_calculator.py # Cost calculation
│
├── frontend/
│   └── index.html           # Dashboard HTML
├── static/
│   ├── script.js            # Dashboard logic JS
│   └── styles.css           # Dashboard CSS
│
├── providers.yaml           # Provider config
├── requirements.txt         # Python dependencies
├── .env                     # API keys (NOT committed)
├── .gitignore
└── usage_logs.json          # Stored logs
```

---

## 🚀 Setup & Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Shehjad2019/multi-llm-gateway.git
cd multi-llm-gateway
```

### 2️⃣ Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables

Create a `.env` file:

```bash
touch .env
```

Add your API keys:

```env
GROQ_API_KEY=your_groq_api_key
OPENAI_API_KEY=your_openai_api_key
```

⚠️ Do not commit `.env` to GitHub.

### 5️⃣ Update `providers.yaml`

Example:

```yaml
providers:
  - name: groq
    model: llama-3.1-8b-instant
    cost_per_1k_tokens: 0.0005
    timeout: 10

  - name: openai
    model: gpt-3.5-turbo
    cost_per_1k_tokens: 0.0015
    timeout: 10
```

### 6️⃣ Run the Server

```bash
uvicorn src.main:app --reload --port 8004
```

Open the dashboard in your browser:

`http://127.0.0.1:8004/`

---

## 📌 API Endpoints

### 🔹 `POST /generate`

Generate a response using LLM routing.

**Request Body:**

```json
{
  "prompt": "Explain black holes simply"
}
```

**Response Example:**

```json
{
  "modelUsed": "groq",
  "tokens": 78,
  "cost": "0.000078",
  "response": "A black hole is..."
}
```

---

### 🔹 `GET /stats`

Aggregate usage statistics:

- Total requests  
- Total tokens  
- Total cost  

---

### 🔹 `GET /health`

Provider health (✔️ or ❌) per provider.

---

### 🔹 `GET /provider-usage`

Provider success/failure counts, latency, cost, and success rate.

---

### 🔹 `GET /history`

Last 5 successful requests with prompts, cost, and latency.

---

## 🧪 Prompt Optimization

If a prompt exceeds a size threshold, it will be trimmed to reduce cost.

The dashboard displays a warning:

- ⚠️ Prompt was trimmed to reduce cost  

---

## 🎨 Dashboard Capabilities

| Section         | Details                                      |
|-----------------|----------------------------------------------|
| Response        | Shows model used, tokens, cost, response     |
| Stats           | Total usage metrics                          |
| Provider Health | Live success/failure status                  |
| Usage Chart     | Bar chart of provider usage                  |
| Analytics       | Latency, success rate, cost per provider     |
| History         | Recent prompt history                        |
| Warning         | Prompt optimized warning                     |

---

## 🧠 Design Decisions

### ✔ Cost-First Routing

Minimize LLM cost by sorting providers by cost per token.

### ✔ Fallback

If the cheapest provider fails → automatically retry the next one.

### ✔ Observability

Detailed structured logs + dashboard insights.

---

## ⚙️ Possible Improvements

- Dockerization  
- Redis instead of JSON logs  
- User authentication  
- Real-time chart streaming  
- Cost prediction modeling  
- Request scheduling & throttling  

---

## 🧑‍💻 Author

**Shehjad Patel**  
BE Computer Engineering  
AI / GenAI System Developer
