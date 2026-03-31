from fastapi import FastAPI
from redis_client import r
import time
import uuid
import redis

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

app = FastAPI()

def fake_ai_call(query):
    time.sleep(2)  # simulate delay
    return f"AI response for: {query}"


def check_rate_limit(user_id):
    key = f"rate:{user_id}"
    
    count = r.incr(key)

    # First request → set expiry
    if count == 1:
        r.expire(key, 30)

    # Limit = 5
    if count > 5:
        return False

    return True

@app.get("/ask")
def ask(query: str):
    user_id = "user1"

    if not check_rate_limit(user_id):
        return {"error": "Rate limit exceeded"}

    job_id = str(uuid.uuid4())

    job = {
        "id": job_id,
        "query": query
    }

    # push job
    import json
    r.lpush("jobs", json.dumps(job))

    return {"status": "queued", "job_id": job_id}


@app.get("/result")
def get_result(job_id: str):
    result = r.get(f"result:{job_id}")

    if not result:
        return {"status": "processing"}

    return {"status": "done", "result": result}