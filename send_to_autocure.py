import asyncio, json, sys
from datetime import datetime, timezone
import requests, websockets

BASE = "http://localhost:9292"
WS = "ws://localhost:9292"
user_id = sys.argv[1] if len(sys.argv) > 1 else "buggyshop"


async def send():
    events = json.load(open("errors.json"))
    async with websockets.connect(f"{WS}/ws/logs/{user_id}") as ws:
        for ev in events:
            ev["level"] = "ERROR"   # server wants uppercase
            ev["source_file"] = ev["source"]
            ev["line_number"] = ev["line"]
            ev["stack_trace"] = ev["traceback"]
            ev["timestamp"] = datetime.now(timezone.utc).isoformat()
            await ws.send(json.dumps(ev))
            print("sent:", ev["error_type"], ev["source"], ev["line"], "level =", ev["level"])
            try:
                reply = await asyncio.wait_for(ws.recv(), timeout=2)
                print("  server replied:", reply[:700])
            except Exception:
                print("  (no reply - good)")
        await asyncio.sleep(3)


def analyze():
    r = requests.post(f"{BASE}/api/v1/analyze/{user_id}")
    print("analyze:", r.status_code, r.text[:700])


asyncio.run(send())
analyze()