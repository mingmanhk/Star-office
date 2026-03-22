#!/usr/bin/env python3
"""
Star Office UI - Guest Agent Push Script
For: PC Agent
Usage: python3 agent_pc.py
"""
import time, urllib.request, json, sys

JOIN_KEY   = "ocj_pc_agent"
AGENT_NAME = "PC 龙虾"
# Replace with your public URL after Cloudflare Tunnel starts:
OFFICE_URL = "https://involves-major-thy-deutschland.trycloudflare.com"
PUSH_INTERVAL = 15  # seconds

def push(state="idle", message="待命中"):
    data = json.dumps({"join_key": JOIN_KEY, "agent_name": AGENT_NAME,
                       "state": state, "message": message}).encode()
    req = urllib.request.Request(f"{OFFICE_URL}/api/agent-push",
          data=data, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.loads(r.read())

if __name__ == "__main__":
    state   = sys.argv[1] if len(sys.argv) > 1 else "idle"
    message = sys.argv[2] if len(sys.argv) > 2 else "PC 待命中"
    print(f"[PC Agent] Pushing state: {state} — {message}")
    while True:
        try:
            result = push(state, message)
            print(f"  ✓ {result}")
        except Exception as e:
            print(f"  ✗ {e}")
        time.sleep(PUSH_INTERVAL)
