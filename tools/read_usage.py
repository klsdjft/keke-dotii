#!/usr/bin/env python3
"""Read Codex quota via official stdio RPC. Never reads credentials or chats."""
import argparse
import datetime
import json
import queue
import shutil
import subprocess
import threading
import time

def next_reset_credit_expiry(summary, now_epoch):
    """Return the next available Codex reset credit expiry, if reported."""
    if not isinstance(summary, dict) or not isinstance(summary.get("credits"), list):
        return None
    upcoming = []
    for credit in summary["credits"]:
        if not isinstance(credit, dict):
            continue
        expiry = credit.get("expiresAt")
        if (credit.get("status") == "available"
                and credit.get("resetType") == "codexRateLimits"
                and type(expiry) is int and now_epoch < expiry <= 253402300799):
            upcoming.append(expiry)
    return min(upcoming, default=None)


def read_usage(executable):
    process = subprocess.Popen(
        [executable, "app-server", "--listen", "stdio://"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        text=True, encoding="utf-8", bufsize=1,
    )
    messages = queue.Queue()

    def receive():
        for line in process.stdout:
            try:
                value = json.loads(line)
                if isinstance(value, dict):
                    messages.put(value)
            except ValueError:
                pass
        messages.put(None)

    threading.Thread(target=receive, daemon=True).start()

    def send(value):
        process.stdin.write(json.dumps(value) + "\n")
        process.stdin.flush()

    def request(request_id, method, params=None):
        send({"id": request_id, "method": method, "params": params or {}})
        deadline = time.monotonic() + 30
        while True:
            try:
                value = messages.get(timeout=max(.01, deadline - time.monotonic()))
            except queue.Empty:
                raise RuntimeError("Codex read timed out") from None
            if value is None:
                raise RuntimeError("Codex app-server exited")
            if value.get("id") == request_id:
                if "error" in value:
                    raise RuntimeError("Codex rejected read; check official Codex login")
                return value.get("result") or {}
            if time.monotonic() >= deadline:
                raise RuntimeError("Codex read timed out")

    try:
        request(1, "initialize", {"clientInfo": {
            "name": "dotii_quota_check", "version": "0.1.0"}})
        send({"method": "initialized", "params": {}})
        result = request(2, "account/rateLimits/read", {"excludeResetCreditDetails": False})
        buckets = result.get("rateLimitsByLimitId") or {}
        if not buckets and isinstance(result.get("rateLimits"), dict):
            buckets = {"codex": result["rateLimits"]}
        windows = []
        for bucket_id, bucket in buckets.items():
            if not isinstance(bucket, dict):
                continue
            for name in ("primary", "secondary"):
                window = bucket.get(name)
                if not isinstance(window, dict):
                    continue
                used = window.get("usedPercent")
                windows.append({
                    "bucket": bucket_id, "window": name,
                    "duration_minutes": window.get("windowDurationMins"),
                    "used_percent": used,
                    "remaining_percent": max(0, min(100, 100-used))
                    if isinstance(used, (int, float)) and not isinstance(used, bool) else None,
                    "resets_at_epoch": window.get("resetsAt"),
                })
        return {"checked_at": datetime.datetime.now().astimezone().isoformat(),
                "source": "account/rateLimits/read", "windows": windows,
                "reset_credit_expires_at_epoch": next_reset_credit_expiry(
                    result.get("rateLimitResetCredits"), int(time.time())
                )}
    finally:
        if process.stdin:
            process.stdin.close()
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--codex", default=shutil.which("codex"))
    args = parser.parse_args()
    if not args.codex:
        parser.error("Codex executable unavailable; supply --codex")
    try:
        print(json.dumps(read_usage(args.codex), ensure_ascii=False, indent=2))
    except (OSError, RuntimeError) as error:
        parser.exit(1, str(error) + "\n")
