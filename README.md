# 🚀 AI Backend System with Redis, Queue & Caching

An interactive AI system that demonstrates **real backend architecture** using:
- Redis (caching + queue)
- Async processing (simulated worker)
- Rate limiting
- LLM integration (Mistral API)
- Observability dashboard (Gradio UI)

---

## 🧠 System Architecture

```
User → Gradio UI
        ↓
   Backend Logic
        ↓
   Redis (Cache + Queue)
        ↓
   Worker (Simulated)
        ↓
   AI API (Mistral)
        ↓
   Response + Metrics
```

---

## ⚡ Features

### ✅ Core Backend Systems
- Redis-based caching (TTL)
- Queue system (job simulation)
- Async processing logic
- Rate limiting (in earlier version)

### 📊 Observability (Key Highlight)
- Cache Hit / Miss indicator
- Queue size tracking
- Response time measurement
- Job lifecycle logs

### 🤖 AI Integration
- Mistral API (via HTTP)
- Optimized with caching layer

---

## 🎯 Why This Project

Most AI apps only show output.

This system shows:
> **how the backend actually works**

- request handling  
- job creation  
- caching optimization  
- system latency  

👉 Designed to demonstrate **real engineering thinking**

---

## 🛠 Tech Stack

- Python
- Gradio (UI)
- Redis (cache + queue)
- Mistral API (LLM)
- Requests (HTTP API)

---

## 🚀 Running Locally

### 1. Clone repo

```bash
git clone <your-repo-url>
cd <repo-name>
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Set API Key

```bash
export MISTRAL_API_KEY="your_key_here"
```

---

### 4. Run app

```bash
python app.py
```

---

### 5. Open browser

http://127.0.0.1:7860

---

## 🌐 Deployment

Deployed on **Render**

### Required Environment Variables:

MISTRAL_API_KEY=your_key

---

## 🧪 How to Test

1. Enter a query  
2. Observe logs:
   - Job created  
   - Cache hit/miss  
   - Processing  
3. Re-run same query → see **cache hit + faster response**

---

## 📈 Example Output

```
Job Created: xxx
Queue Size Before: 0
Cache Miss ❌
Processing...
Done ✅
```

---

## 🔥 Key Learnings

- Designing async systems with Redis  
- Handling real-world API failures  
- Caching strategies for LLM cost optimization  
- Building observable backend systems  
- Deploying AI systems to production  

---

## 🚀 Future Improvements

- Multi-worker system (true async)  
- Real-time monitoring dashboard  
- Multi-agent architecture  
- Metrics visualization (graphs)  
- Docker-based deployment  

---

## 📌 Note

- Redis is optional in deployed version (fallback to in-memory)  
- Full async system implemented in local development version  

---

## 👨‍💻 Author

Built as a backend systems project to explore:
> AI + Infrastructure + Performance optimization
