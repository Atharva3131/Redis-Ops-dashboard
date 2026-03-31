import gradio as gr
import time
import json
import uuid
import requests
import os

# =========================
# 🔌 REDIS OR FALLBACK
# =========================
USE_REDIS = True

try:
    import redis
    r = redis.Redis(host='localhost', port=6379, decode_responses=True)
    r.ping()
except:
    USE_REDIS = False
    print("⚠️ Redis not available — using in-memory store")

# Fallback memory
cache_store = {}
queue_store = []

# =========================
# 🤖 AI CALL (MISTRAL HTTP)
# =========================
def call_ai(query):
    api_key = os.getenv("MISTRAL_API_KEY")

    if not api_key:
        return "❌ Missing API Key. Set MISTRAL_API_KEY in environment."

    url = "https://api.mistral.ai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "mistral-small-latest",
        "messages": [
            {"role": "user", "content": query}
        ]
    }

    res = requests.post(url, headers=headers, json=payload)
    data = res.json()

    return data["choices"][0]["message"]["content"]


# =========================
# ⚙️ MAIN SYSTEM LOGIC
# =========================
def run_system(query):
    start_time = time.time()
    logs = ""

    job_id = str(uuid.uuid4())
    logs += f"Job Created: {job_id}\n"

    # =================
    # QUEUE SIZE
    # =================
    if USE_REDIS:
        queue_size = r.llen("jobs")
    else:
        queue_size = len(queue_store)

    logs += f"Queue Size Before: {queue_size}\n"

    # =================
    # CACHE CHECK
    # =================
    cache_key = f"ai:{query}"

    if USE_REDIS:
        cached = r.get(cache_key)
    else:
        cached = cache_store.get(cache_key)

    if cached:
        logs += "Cache Hit ✅\n"
        response_time = round(time.time() - start_time, 2)
        return logs, cached, job_id, response_time, queue_size

    logs += "Cache Miss ❌\n"

    # =================
    # QUEUE JOB
    # =================
    job = {"id": job_id, "query": query}

    if USE_REDIS:
        r.lpush("jobs", json.dumps(job))
    else:
        queue_store.append(job)

    logs += "Job queued\n"

    # =================
    # PROCESS (SIMULATED WORKER)
    # =================
    logs += "Processing...\n"

    result = call_ai(query)

    # =================
    # STORE CACHE
    # =================
    if USE_REDIS:
        r.setex(cache_key, 60, result)
        r.rpop("jobs")
    else:
        cache_store[cache_key] = result
        queue_store.pop(0)

    logs += "Done ✅\n"

    response_time = round(time.time() - start_time, 2)

    return logs, result, job_id, response_time, queue_size


# =========================
# 🎨 UI
# =========================
with gr.Blocks() as demo:
    gr.Markdown("# 🚀 AI Backend System Dashboard")
    gr.Markdown("Redis + Queue + Cache + AI (Mistral)")

    query = gr.Textbox(label="Enter Query")

    btn = gr.Button("Run System")

    logs = gr.Textbox(label="System Logs", lines=10)
    output = gr.Textbox(label="LLM Response")
    job = gr.Textbox(label="Job ID")
    latency = gr.Textbox(label="Response Time (sec)")
    queue = gr.Textbox(label="Queue Size")

    btn.click(
        run_system,
        inputs=query,
        outputs=[logs, output, job, latency, queue]
    )

demo.launch(server_name="0.0.0.0", server_port=10000)