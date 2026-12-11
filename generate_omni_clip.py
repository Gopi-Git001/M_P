import base64
import json
import os
import sys
import time
import urllib.request
import urllib.error

ENV_PATH = r"C:\Users\akhil\Documents\antigravity\VIDEOS\.env"

def load_api_key():
    for path in (r"C:\Users\akhil\Documents\antigravity\.env", ENV_PATH):
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("GEMINI_API_KEY="):
                        val = line.split("=", 1)[1].strip().strip('"').strip("'")
                        if val:
                            return val
    raise RuntimeError("GEMINI_API_KEY not found in .env")

def summarize(obj):
    if isinstance(obj, dict):
        return {
            k: (f"<str len={len(v)}>" if isinstance(v, str) and len(v) > 250 else summarize(v))
            for k, v in obj.items()
        }
    if isinstance(obj, list):
        return [summarize(x) for x in obj[:10]]
    return obj

def find_video_blob(obj):
    if isinstance(obj, dict):
        t = str(obj.get("type", "")).lower()
        mime = str(obj.get("mime_type", obj.get("mimeType", ""))).lower()
        if ("video" in t or "video" in mime) and isinstance(obj.get("data"), str) and len(obj["data"]) > 1000:
            return ("base64", obj["data"])
        if ("video" in t or "video" in mime) and isinstance(obj.get("uri"), str):
            return ("uri", obj["uri"])
        if "inlineData" in obj and isinstance(obj["inlineData"], dict):
            m = str(obj["inlineData"].get("mimeType", "")).lower()
            d = obj["inlineData"].get("data", "")
            if "video" in m and len(d) > 1000:
                return ("base64", d)
        for v in obj.values():
            found = find_video_blob(v)
            if found:
                return found
    elif isinstance(obj, list):
        for item in obj:
            found = find_video_blob(item)
            if found:
                return found
    return None

def post_json(url, payload, api_key, timeout=300):
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8"))

def get_json(url, api_key, timeout=60):
    req = urllib.request.Request(url, headers={"x-goog-api-key": api_key}, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8"))

def main():
    if len(sys.argv) < 4:
        print("Usage: python generate_omni_clip.py <prompt_file> <output_mp4> <duration_str> [img1 img2 img3 ...]")
        sys.exit(1)

    prompt_file = sys.argv[1]
    output_mp4 = sys.argv[2]
    duration_str = sys.argv[3]
    img_paths = sys.argv[4:]

    api_key = load_api_key()
    with open(prompt_file, "r", encoding="utf-8") as f:
        prompt_text = f.read().strip()

    if "```text" in prompt_text:
        start = prompt_text.index("```text") + len("```text")
        end = prompt_text.index("```", start)
        prompt_text = prompt_text[start:end].strip()

    input_parts = []
    for idx, ipath in enumerate(img_paths, 1):
        with open(ipath, "rb") as imgf:
            b64 = base64.b64encode(imgf.read()).decode("ascii")
        ext = os.path.splitext(ipath)[1].lower()
        mime = "image/png" if ext == ".png" else "image/jpeg"
        input_parts.append({"type": "text", "text": f"Reference Ingredient {idx} ({os.path.basename(ipath)}):"})
        input_parts.append({"type": "image", "mime_type": mime, "data": b64})
    input_parts.append({"type": "text", "text": prompt_text})

    url = "https://generativelanguage.googleapis.com/v1beta/interactions"
    payload = {
        "model": "gemini-omni-1.2-flash",
        "input": input_parts,
        "response_format": {
            "type": "video",
            "aspect_ratio": "9:16",
            "duration": duration_str,
            "resolution": "720p"
        },
        "background": True
    }

    t0 = time.time()
    try:
        status, result = post_json(url, payload, api_key, timeout=300)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        print(f"HTTP ERROR {e.code}: {body[:1200]}")
        sys.exit(2)

    interaction_id = result.get("id") or result.get("name")
    cur_status = str(result.get("status", "")).lower()
    while cur_status in ("in_progress", "pending", "running", "queued", "processing") and interaction_id:
        time.sleep(8)
        poll_url = (
            f"https://generativelanguage.googleapis.com/v1beta/{interaction_id}"
            if interaction_id.startswith("interactions/")
            else f"https://generativelanguage.googleapis.com/v1beta/interactions/{interaction_id}"
        )
        _, result = get_json(poll_url, api_key)
        cur_status = str(result.get("status", "")).lower()
        print(f"Poll ({time.time()-t0:.1f}s): status={cur_status}")
        if time.time() - t0 > 600:
            print("TIMEOUT waiting for interaction completion.")
            sys.exit(3)

    if cur_status in ("failed", "error", "cancelled"):
        print("GENERATION FAILED:")
        print(json.dumps(summarize(result), indent=2))
        sys.exit(4)

    found = find_video_blob(result)
    if not found:
        print("NO VIDEO FOUND IN RESPONSE:")
        print(json.dumps(summarize(result), indent=2))
        sys.exit(5)

    os.makedirs(os.path.dirname(output_mp4), exist_ok=True)
    kind, val = found
    if kind == "base64":
        raw_bytes = base64.b64decode(val)
    else:
        req = urllib.request.Request(val, headers={"x-goog-api-key": api_key})
        with urllib.request.urlopen(req, timeout=180) as r:
            raw_bytes = r.read()

    with open(output_mp4, "wb") as outf:
        outf.write(raw_bytes)
    print(f"SAVED VIDEO ({kind}): {output_mp4} ({len(raw_bytes)} bytes) in {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
