"""One client for any OpenAI-compatible API (Groq, Cerebras, Ollama)."""
import json, os, time, urllib.request, urllib.error
from pathlib import Path

env = Path(__file__).with_name(".env")
if env.exists():
    for line in env.read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())

def call_api(system, user, retries=5):
    body = json.dumps({
        "model": os.environ["LLM_MODEL"],
        "temperature": 0.2,
        "messages": [{"role": "system", "content": system},
                     {"role": "user", "content": user}],
    }).encode()
    req = urllib.request.Request(
        os.environ["LLM_BASE_URL"].rstrip("/") + "/chat/completions", data=body,
        headers={"Content-Type": "application/json", "User-Agent": "evo-agents/0.1",
                 "Authorization": "Bearer " + os.environ.get("LLM_API_KEY", "none")})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)["choices"][0]["message"]["content"]
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or attempt == retries - 1:
                raise RuntimeError(f"API error {e.code}: {e.read().decode()[:300]}")
            time.sleep(5 * 2 ** attempt)

import hashlib

CACHE = Path(__file__).with_name("cache")

def ask(system, user):
    CACHE.mkdir(exist_ok=True)
    key = json.dumps([os.environ["LLM_MODEL"], system, user])
    file = CACHE / (hashlib.sha256(key.encode()).hexdigest() + ".txt")
    if file.exists():
        return file.read_text(encoding="utf-8")
    reply = call_api(system, user)
    file.write_text(reply, encoding="utf-8")
    return reply