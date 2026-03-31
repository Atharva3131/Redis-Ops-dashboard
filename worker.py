import redis
import json
import logging
import os
import requests


# 🔧 Logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# 🔌 Redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

# ⚙️ Config
MAX_RETRIES = 3
RESULT_TTL = 300
CACHE_TTL = 60



def real_ai_call(query):
    url = "https://api.mistral.ai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {os.getenv('MISTRAL_API_KEY')}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "mistral-small-latest",
        "messages": [
            {"role": "user", "content": query}
        ]
    }

    response = requests.post(url, headers=headers, json=payload)

    data = response.json()

    return data["choices"][0]["message"]["content"]

# 🔁 Worker loop
while True:
    try:
        _, job = r.brpop("jobs")
        job_data = json.loads(job)

        job_id = job_data["id"]
        query = job_data["query"]
        retries = job_data.get("retries", 0)

        logging.info(f"Processing job_id={job_id}, attempt={retries+1}")

        r.set(f"status:{job_id}", "processing")

        # ⚡ Cache check
        cache_key = f"ai:{query}"
        cached = r.get(cache_key)

        if cached:
            logging.info(f"Cache hit: {query}")
            r.setex(f"result:{job_id}", RESULT_TTL, cached)
            r.set(f"status:{job_id}", "done")
            continue

        # 🔥 AI Call
        result = real_ai_call(query)

        # store cache
        r.setex(cache_key, CACHE_TTL, result)

        # store result
        r.setex(f"result:{job_id}", RESULT_TTL, result)

        r.set(f"status:{job_id}", "done")

        logging.info(f"Completed job_id={job_id}")

    except Exception as e:
        logging.error(f"Error processing job_id={job_id}: {e}")

        if retries < MAX_RETRIES:
            job_data["retries"] = retries + 1
            r.lpush("jobs", json.dumps(job_data))
            logging.info(f"Retrying job_id={job_id} (retry {retries+1})")
        else:
            r.set(f"result:{job_id}", "FAILED")
            r.set(f"status:{job_id}", "failed")
            logging.error(f"Job failed permanently: job_id={job_id}")